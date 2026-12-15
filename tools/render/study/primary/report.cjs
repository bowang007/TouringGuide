// Export a printable, locally shareable review and the first board as a PNG.
const puppeteer = require('puppeteer-core');
const path = require('node:path');
const fs = require('node:fs');
const {execFileSync} = require('node:child_process');

async function main() {
  const url = new URL('assets/study/?study=primary',process.env.TOUR_BASE || 'http://127.0.0.1:8765/');
  const directory = path.resolve(__dirname,'../../../../assets/study/primary');
  const temp = path.resolve(__dirname,'../../.cache/study/primary');
  fs.mkdirSync(temp, {recursive:true});
  const pdf = path.join(temp,'boards.pdf');
  const browser = await puppeteer.launch({headless:'new', executablePath:process.env.TOUR_CHROME || '/usr/bin/google-chrome'});
  try {
    const page=await browser.newPage();
    await page.setViewport({width:1280,height:900,deviceScaleFactor:1.5});
    await page.goto(url.href);
    await page.waitForSelector('[data-room="plan"]');
    await page.evaluate(async()=>{
      const {annotatedPlan} = await import('./primary/plan.js');
      document.title = '1095 W McKinley · Primary bathroom';
      document.querySelector('link[rel=stylesheet]').remove();
      const header = (num, label)=>`<header><span>1095 W McKinley &nbsp; / &nbsp; Primary bath</span><span>${label} &nbsp; · &nbsp; 0${num} / 04</span></header>`;
      const footer = '<footer><span>Concept based on the December 9, 2026 drawings &nbsp; · &nbsp; Dimensions are approximate. Confirm details with the architect.</span><span>Layout study</span></footer>';
      const image=(plan,room,caption)=>`<figure><img src="primary/${plan}/${room}.webp"><figcaption>${caption}</figcaption></figure>`;
      const note=(title,text)=>`<div><h3>${title}</h3><p>${text}</p></div>`;
      const spread=(n,label,title,intro,pics,notes)=>`<section>${header(n,label)}
        <h1>${title}</h1><p class="intro">${intro}</p><div class="pair">${pics}</div>
        <div class="notes">${notes}</div>${footer}</section>`;

      document.body.innerHTML = `<section>
        ${header(1,'Proposed plan')}
        <div class="cover">
          <div>
            <div class="plan"><img src="primary/option/plan.webp">${annotatedPlan('option')}</div>
            <div class="scale">9′6″ across &nbsp; × &nbsp; 9′5″ deep &nbsp; · &nbsp; Entry from the bedroom at top right</div>
          </div>
          <div class="story">
            <div class="kicker">Within the existing walls</div>
            <h1>More room<br>in the shower</h1>
            <p>Keep the freestanding tub, double vanity and toilet in place. Widen the shower by a foot and take the door swings out of the room.</p>
            ${note('01 &nbsp; / &nbsp; A 4′ square shower','Enter through a 30″ gap between two fixed glass panels. About 45″ remains between the glass and the vanity.')}
            ${note('02 &nbsp; / &nbsp; Daylight at the tub','Keep the 58″ × 31″ oval beneath the frosted window and skylight. The two sinks opposite stay 41″ apart, center to center.')}
            ${note('03 &nbsp; / &nbsp; Privacy at the entry','A short oak screen softens the view of the toilet. The bathroom door slides left into the wall so the linen cabinet stays accessible.')}
          </div>
        </div>${footer}</section>`
      + spread(2,'Shower','Trade a door swing for a larger shower',
        'The walk-in stays in the same corner. Keep the existing rain head and niche, with a longer glass panel beside the tub.',
        image('original','entry','December 9 &nbsp; · &nbsp; 36″ × 48″, hinged door') + image('option','entry','Proposal &nbsp; · &nbsp; 48″ × 48″, open entry'),
        note('Space inside','The 48″ footprint measures about 47″ by 47″ after tile and glass. The open side faces the vanity, with a short fixed panel beside the towels.')
        + note('Water control','The point drain stays. A second grate marks the entrance. Have the architect verify floor depth, slope, drain connections and waterproofing.')
        + note('Before ordering glass','Check spray from both shower heads at the opening. If water reaches the vanity aisle, allow for a hinged panel and verify its swing.'))
      + spread(3,'Tub and vanity','Keep the window and both sinks',
        'The freestanding tub gets the daylight. Across the room, two oak mirrors and the cream vanity anchor the stone wall.',
        image('option','soak','Proposal &nbsp; · &nbsp; The tub, toilet and bedroom beyond') + image('option','vanity','Proposal &nbsp; · &nbsp; The 77″ vanity and center drawers'),
        note('Tub comfort','Try the 58″ oval for back support and soaking depth. Check that the spaces behind the tub and beside the fixed glass can be cleaned.')
        + note('Space for two','The basins stay 41″ apart. The aisle narrows from 57″ to about 45″. A person at the sink or an open drawer takes up some of that width.')
        + note('Finishes','Light stone-look porcelain brightens the floor. Use warm ivory tile inside the shower, oak for the removable tub tray and brushed nickel for the fittings.'))
      + spread(4,'Toilet and entry','A little more privacy at the door',
        'The oak screen projects just over 12″. It hides the tank from the entry while leaving part of the bowl visible.',
        image('original','screen','December 9 &nbsp; · &nbsp; From the entry toward the window') + image('option','screen','Proposal &nbsp; · &nbsp; Same position with the oak screen'),
        note('Room to turn','The toilet center is about 17″ from the oak and 22″ from the tub edge. The diagonal from screen to counter is 30″. The opening between the bath jambs is 29¼″.')
        + note('Two separate doors','The proposed bath door slides west. The suite door from the earlier study slides north. Confirm framing, wiring, water lines, shelf support and privacy seals.')
        + note('Linen storage','The earlier shared bath option reduces the linen front from 22″ to 16″. This shower layout also works with the original shared bath wall and wider cabinet.'));
      const css=document.createElement('style');
      css.textContent=`
        @page {size:1280px 900px;margin:0}
        *{box-sizing:border-box}
        body{margin:0;font:19px/1.47 Arial,sans-serif;color:#1d3f35;background:#faf9f4}
        section{position:relative;width:1280px;height:900px;padding:32px 54px 0;break-after:page}
        section:last-child{break-after:auto}
        header,footer{display:flex;justify-content:space-between}
        header,.kicker,h3,.scale,figcaption{font:bold 14px/1.3 Arial,sans-serif;letter-spacing:.09em;text-transform:uppercase}
        header{border-bottom:1px solid #c3cfc6;padding-bottom:17px}
        header span:last-child,.kicker,.pair figure:first-child figcaption{color:#884c31}
        footer{position:absolute;left:54px;right:54px;bottom:23px;padding-top:13px;border-top:1px solid #c3cfc6;color:#4c6057;font-size:14px}
        .cover{display:grid;grid-template-columns:668px 1fr;gap:50px;align-items:center;margin-top:28px}
        .plan{position:relative;border-radius:4px;overflow:hidden}
        .plan svg{position:absolute;inset:0;width:100%}
        .scale{font-size:12px;color:#526457;text-align:center;margin-top:18px}
        h1{font:normal 53px/1.06 Georgia,serif;letter-spacing:-.038em;margin:23px 0 10px}
        .story h1{font-size:65px;line-height:1;margin:14px 0 20px}
        .story>p{font-size:21px;line-height:1.45}
        .story>div:not(.kicker){border-top:1px solid #c3cfc6;margin-top:22px;padding-top:18px}
        h3{margin:0 0 7px;letter-spacing:.055em}
        p{margin:0;color:#42584e}
        .pair{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:25px}
        img{display:block;width:100%}
        figure{margin:0}
        figcaption{font-size:13px;letter-spacing:.045em;margin-top:11px}
        .notes{display:grid;grid-template-columns:repeat(3,1fr);gap:29px;margin-top:31px}
        .notes p{font-size:17px}
      `;
      document.head.append(css);
      await document.fonts.ready;
      await Promise.all([...document.images].map(i=>i.decode()));
      for(const page of document.querySelectorAll('section')){
        const end=page.querySelector('.cover,.notes').getBoundingClientRect().bottom;
        if(end+9>page.querySelector('footer').getBoundingClientRect().top || page.scrollWidth>1280) throw Error('Page overflow '+page.querySelector('h1').textContent);
      }
    });
    await page.screenshot({path:path.join(directory,'primary-plan.png'),clip:{x:0,y:0,width:1280,height:900}});
    await page.pdf({path:pdf, printBackground:true, preferCSSPageSize:true});
  } finally {await browser.close();}
  execFileSync('gs',['-q','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dAutoFilterColorImages=false',
    '-dColorImageFilter=/DCTEncode','-dJPEGQ=93','-sOutputFile='+path.join(directory,'McKinley-primary-bath.pdf'),pdf]);
}
main().catch(e=>{console.error(e);process.exitCode=1});
