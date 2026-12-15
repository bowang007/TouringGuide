// Run against a local server after publishing the study. Requires the web tests' Puppeteer and Ghostscript.
const { execFileSync } = require('node:child_process');
const { mkdirSync } = require('node:fs');
const path = require('node:path');
const puppeteer = require('puppeteer-core');

async function main() {
  const base = new URL('assets/study/', process.env.TOUR_BASE || 'http://127.0.0.1:8765/');
  const out = path.resolve(__dirname, '../.cache/study/comparison.pdf');
  const dest = path.resolve(__dirname, '../../../assets/study/McKinley-layout-study.pdf');
  mkdirSync(path.dirname(out), { recursive: true });
  const browser = await puppeteer.launch({executablePath: process.env.TOUR_CHROME || '/usr/bin/google-chrome',
    args: (process.env.TOUR_CHROME_ARGS || '--use-angle=gl-egl').split(/\s+/), headless: 'new'});
  try {
    const page = await browser.newPage();
    await page.setViewport({width: 1200, height: 820});
    await page.goto(base.href);
    await page.evaluate(async () => {
      const { rooms } = await import('./rooms.js');
      const { createEngine } = await import('../js/tour/engine.js');
      const { footprint } = await (await fetch('../data/tour.json')).json();
      const measured = rooms.filter(r => r.span?.original);
      // Separate centers for tight crops on paper. Reuse the viewer's dimension endpoints.
      const crops = { dining: [28, 13.5, 13], living: [33.3, 7.15, 10],
        bath: [12.45, 24, 8.7], suite: [9.05, 17.05, 8.4] };
      const details = {};
      let map, pins;
      for (const plan of ['original', 'option']) {
        const canvas = document.createElement('canvas');
        const model = createEngine(canvas, { footprint, clipY: 3.7, capColor: 0x46463f, warm: false });
        await model.load(plan === 'option' ? 'option.glb' : '../model/house.glb');
        model.setBackground(0xfaf9f5);
        model.setMode('floorplan');
        model.setAdaptation([1.52,1.52,1.52], null, true);
        model.setClassOpacity('decor_high', 0);
        const shot = (x, z, feet, width = 780, height = 660) => {
          model.render({ortho: {halfHeight:feet/2}, eye:[x,80,z], aim:[x,0,z], up:[0,0,-1], width, height});
          return canvas.toDataURL('image/jpeg', .95);
        };
        if (plan === 'option') {
          map = shot(19.7, 26.8, 56.8, 1120, 1440);
          pins = rooms.map((room, n) => {
            const p = model.project([room.plan[0], 0, room.plan[1]]);
            return '<i style="left:' + (p.x+1)*50 + '%;top:' + (1-p.y)*50 + '%">' + (n+1) + '</i>';
          }).join('');
        }
        details[plan] = measured.map(room => {
          const img = shot(...crops[room.id]);
          const project = (x,z) => {
            const p = model.project([x, 0, z]);
            return [(p.x+1)*130, (1-p.y)*110];
          };
          const span = room.span[plan];
          const [x, y] = project(...span);
          const [u, v] = project(...span.slice(2));
          const vertical = x === u;
          const ticks = vertical
            ? `M${x-5} ${y}h10M${u-5} ${v}h10` : `M${x} ${y-5}v10M${u} ${v-5}v10`;
          const label = plan === 'original' ? room.before : room.after;
          const cx = (x+u)/2 + (vertical ? 35 : 0), cy = (y+v)/2 - (vertical ? 0 : 20);
          const ink = plan === 'original' ? '#924a2c' : '#235742';
          const line = `M${x} ${y}L${u} ${v}${ticks}`;
          return `<div class="crop"><img src="${img}"><svg viewBox="0 0 260 220">
            <path d="${line}" stroke="#162b25" stroke-width="4"/><path d="${line}" stroke="white" stroke-width="2"/>
            <rect x="${cx-25}" y="${cy-12}" width="50" height="24" rx="3" fill="${ink}"/>
            <text x="${cx}" y="${cy+5}" text-anchor="middle" fill="white" font-size="14" font-weight="bold">${label}</text>
          </svg></div>`;
        }).join('');
        model.dispose();
      }
      document.title = '1095 W McKinley · Layout study';
      document.head.querySelectorAll('link[rel=stylesheet]').forEach(node => node.remove());
      const heading = name => `<header><b>1095 W McKinley &nbsp; / &nbsp; Layout study</b><span>${name}</span></header>`;
      const foot = n => `<footer><span>December 9, 2026 &nbsp; / &nbsp; A2.1 &nbsp; · &nbsp; Model dimensions are approximate. Confirm construction details with the architect.</span><b>0${n} &nbsp; / &nbsp; 08</b></footer>`;
      document.body.innerHTML = `
        <section>
          ${heading('Overview')}
          <div class="intro">
            <div><div class="map"><img src="${map}">${pins}</div>
              <div class="caption">New layout &nbsp; · &nbsp; Garden above, street below</div>
            </div>
            <div class="summary">
              <h1>Six changes inside the same footprint</h1>
              <p>Keep the gabled entry, vaulted front room and separate island and dining table. The main decisions concern the shared bath and the primary suite entrance.</p>
              <h3>Review with the architect first</h3>
              <p>Moving the bath wall trades six inches of hall and linen storage for more space beside the toilet. A pocket door clears the route into the primary bath if the partition can take it.</p>
              <h3>Try the furniture changes now</h3>
              <p>Seat six at the table most days and allow more legroom at the sofa. The fourth room can double as an office if a single guest bed is enough.</p>
              <div class="index">${rooms.map((r,i) => `<div><i>${i+1}</i>${r.label}<span>p. ${i+3}</span></div>`).join('')}</div>
            </div>
          </div>
          ${foot(1)}
        </section>
        <section>
          ${heading('Plan details')}
          <h1>Where the extra space comes from</h1>
          <div class="plans">
            <div class="crops">${measured.map(room => `<b>${room.measure}</b>`).join('')}</div>
            <h3>December 9 model</h3>
            <div class="crops">${details.original}</div>
            <h3>New layout</h3>
            <div class="crops">${details.option}</div>
            <p>Each pair uses the same scale. The suite measurement shows the approach to the bath. The bath door still occupies part of the opening.</p>
          </div>
          ${foot(2)}
        </section>` + rooms.map((room,i) => `
          <section>
            ${heading('0' + (i+1) + ' &nbsp; / &nbsp; ' + room.label)}
            <h1>${room.title}</h1>
            <div class="pair">
              <div><h3>December 9 model</h3><img src="original/${room.id}.webp"></div>
              <div><h3>New layout</h3><img src="option/${room.id}.webp"></div>
            </div>
            <div class="notes">
              <div><h3>Proposed change</h3><p>${room.detail}</p></div>
              <div><h3>What to check</h3><p>${room.note}</p></div>
              <div><h3>${room.measure}</h3><div class="measure">${room.before} <span>→</span> <b>${room.after}</b></div></div>
            </div>
            ${foot(i+3)}
          </section>`).join('');
      const css = document.createElement('style');
      css.textContent = `
        @page {size:1200px 820px;margin:0}
        * {box-sizing:border-box}
        body {margin:0;background:#faf9f5;font:18px/1.45 Arial,sans-serif;color:#263d35}
        section {position:relative;break-after:page;width:1200px;height:820px;padding:32px 46px}
        section:last-child {break-after:auto}
        header,footer {display:flex;justify-content:space-between;align-items:center}
        header,h3,.caption {font:bold 13px/1.3 Arial,sans-serif;text-transform:uppercase;letter-spacing:.105em}
        header {border-bottom:1px solid #c3cec5;padding-bottom:16px}
        header span,.pair div:first-child h3 {color:#944c30}
        footer {font-size:13px;color:#5e665f;border-top:1px solid #c3cec5;padding-top:14px;position:absolute;bottom:23px;left:46px;right:46px}
        h1 {font:normal 47px/1.04 Georgia,serif;letter-spacing:-.035em;margin:25px 0}
        h3 {margin:0 0 10px;letter-spacing:.06em;color:#27583f}
        p {margin:0;color:#46584f}
        .intro {display:grid;grid-template-columns:480px 1fr;align-items:center;gap:50px;margin-top:21px}
        .summary h1 {font-size:60px;text-wrap:balance;margin:0 0 18px}
        .summary h3 {margin:25px 0 8px}
        .summary p {font-size:19px}
        .map {position:relative;width:480px}
        img {width:100%;display:block}
        i {display:inline-grid;place-items:center;font:bold 15px Arial,sans-serif;color:white;background:#235742;border-radius:100%;width:27px;height:27px}
        .map i {position:absolute;transform:translate(-50%,-50%);outline:2px solid white;box-shadow:0 2px 8px #0006}
        .index {display:grid;grid-template-columns:1fr 1fr;column-gap:28px;margin-top:25px}
        .index div {display:flex;align-items:center;gap:12px;border-top:1px solid #c3cec5;font-size:16px;padding:9px 0}
        .index span {margin-left:auto;color:#65726a;font-size:14px}
        .caption {text-align:center;color:#5d685e;margin-top:9px;font-size:12px}
        .pair {display:grid;grid-template-columns:1fr 1fr;gap:18px}
        .crops {display:grid;grid-template-columns:repeat(4,1fr);gap:18px;font-size:16px}
        .crop {position:relative}
        .crop svg {position:absolute;inset:0;width:100%}
        .plans h3 {margin:15px 0 7px}
        .plans h3:first-of-type {color:#944c30}
        .plans p {margin-top:13px;font-size:15px}
        .notes {display:grid;grid-template-columns:1.05fr 1.25fr .85fr;gap:30px;margin-top:30px}
        .notes div {font-size:17px}
        .notes .measure {font:36px/1.3 Georgia,serif;white-space:nowrap;color:#596961}
        .measure b {font-weight:normal;color:#21543f}
        .measure span {font:26px Arial;color:#858c81}
      `;
      document.head.append(css);
      await document.fonts.ready;
      await Promise.all([...document.images].map(img => img.decode()));
      for (const section of document.querySelectorAll('section')) {
        const content = section.querySelector('.notes, .intro, .plans').getBoundingClientRect();
        if (content.bottom > section.querySelector('footer').getBoundingClientRect().top - 5 ||
            section.scrollWidth > 1200) throw Error('Page overflow: ' + section.querySelector('h1').textContent);
      }
    });
    await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  } finally {
    await browser.close();
  }
  execFileSync('gs', ['-q', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-dAutoFilterColorImages=false',
    '-dColorImageFilter=/DCTEncode', '-dJPEGQ=92', '-sOutputFile=' + dest, out]);
  console.log(dest);
}
main().catch(e => { console.error(e); process.exitCode = 1; });
