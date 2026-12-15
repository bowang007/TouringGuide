// Export a three-sheet proposal from the measured plan and matched perspectives.
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const {pathToFileURL} = require('node:url');
const puppeteer = require('puppeteer-core');
const root = path.resolve(__dirname,'../../.cache/study/proposal');
const dest = path.resolve(__dirname,'../../../../assets/study/proposal');
const data = require(path.join(root,'proposal.json'));
const inches = n=>Math.round(n)+'″';
const green='#174539',rust='#924726';
function tag(x,y,w,t,color=green){
  return `<rect x="${x-w/2}" y="${y-24}" width="${w}" height="48" rx="6" fill="${color}" fill-opacity=".96"/>
    <text x="${x}" y="${y+10}" fill="white" text-anchor="middle" font-size="29" font-weight="bold">${t}</text>`;
}
const line=(s,color='#203530')=>`<path d="${s}" stroke="${color}" fill="none" stroke-width="8"/><path d="${s}" fill="none" stroke="white" stroke-width="3.25"/>`;
const plan = `<figure class="square"><img src="after/plan.png" alt="Proposed primary bathroom plan">
  <svg viewBox="0 0 1000 1000">
    <path d="M12 575H369 M369 840V985 M353 838V983 M337 833V977" fill="none" stroke="white" stroke-width="10"/>
    <path d="M12 575H369 M369 840V985 M353 838V983 M337 833V977" fill="none" stroke="#176478" stroke-width="5"/>
    <path stroke="${rust}" d="M639 10V215" stroke-width="12"/>
    ${tag(830,86,154,'Entry')}
    ${tag(496,281,132,'Toilet')}
    ${tag(152,365,157,'58″ tub')}
    ${tag(794,167,216,'24″ screen',rust)}
    ${line('M642 167H686',rust)}
    ${line('M645 215L815 417 M631 226l28 -22 M801 428l28 -22',rust)}
    ${tag(729,315,99,inches(data.corner_gap),rust)}
    ${tag(876,682,213,'66″ vanity')}
    ${tag(178,715,193,'42 × 48″')}
    ${tag(178,768,154,'Shower')}
    ${line('M373 875H815 M373 858v34 M815 858v34')}
    ${tag(593,875,193,inches(data.aisle)+' aisle')}
    ${line('M370 582V830 M356 582h28 M356 830h28 M384 703H423')}
    ${tag(511,703,176,inches(data.opening)+' entry')}
  </svg></figure>`;
function house(){
  const pos=(x,z)=>`left:${(50+100*(x-19.71)/43.2).toFixed(2)}%;top:${(50+100*(z-26)/59.62).toFixed(2)}%`;
  const labels = [[5.5,6.6,'Primary'],[16.86,6.6,'Bedroom 2'],[7,46.6,'Bedroom 3'],[6.23,32.35,'Office / guest'],
    [33.3,5.65,'Living'],[30.2,14.05,'Dining'],[29.57,23,'Kitchen'],[30.9,40,'Garage'],[18.51,48.5,'Entry'],[6.5,39.1,'Bath'],
    [5.3,23.55,'Primary bath'],[12.7,24.46,'Bath']];
  return `<figure class="house"><img src="after/house.png" alt="Proposed floor plan">
    ${labels.map(([x,z,t])=>`<b style="${pos(x,z)}">${t}</b>`).join('')}
    <svg viewBox="0 0 1000 1380">
      <rect x="410" y="435" width="148" height="41" stroke="white" fill="none" stroke-width="10"/>
      <rect x="410" y="435" width="148" height="41" stroke="${rust}" fill="none" stroke-width="6"/>
      ${line('M484 478V527',rust)}
      ${tag(484,543,281,'New cabinet',rust)}
    </svg></figure>`;
}
const photo=(desc,file,label)=>`<figure class="${desc}"><img src="${file}.png" alt="${label}"><span>${label}</span></figure>`;
function sheet(num,topic,html,footer){
 return `<section class="s${num}"><header><span>1095 W McKinley &nbsp; / &nbsp; Recommended plan</span><span>${topic} &nbsp; · &nbsp; 0${num} / 03</span></header>
   <main>${html}</main><footer>${footer}</footer></section>`;
}
const content=[
  sheet(1,'Primary bath',`<h1>A more private entrance to the bath</h1>
   <div class="pair">
    <div>${plan}
     <div class="desc"><h3>Make the turn around the screen</h3>
     <p>The diagonal gap is ${inches(data.corner_gap)}. The pocket doorway measures 29¼″ between jambs. The shower glass is shown stacked open.</p></div>
    </div>
    <div class="right">
     ${photo('bath','after/turn','From the entrance')}
     ${photo('bath','after/basins','At the double vanity')}
     <p>The 66″ vanity keeps both sinks ${inches(data.sinks)} apart on center. Giving up 11″ of counter lets the oak screen extend another foot.</p>
    </div>
   </div>`,'Concept measurements from the model. Confirm the glass hardware, drainage, pocket framing, switch locations and sink plumbing with the project team.'),
  sheet(2,'Whole house',`<div class="wide">${house()}
    <article><h1>Storage between the bedrooms and dining room</h1>
     <p>Replace the floating shelf with a 6′ built-in. Keep the artwork and use the stone counter for serving when guests come over.</p>
     ${photo('buffet','after/cabinet','Looking toward the bedrooms')}
     <div class="list">
       <div><h3>18″ linen cabinet</h3><p>Keep towels and spare sheets near the shared bath. Its wider layout left less room for linen storage.</p></div>
       <div><h3>54″ serving counter</h3><p>Six shallow drawers hold cutlery, napkins and plates. The cabinet projects about 16″ including the pull.</p></div>
     </div>
    </article></div>`,'The plan keeps the existing house footprint and shows a guest daybed in Bedroom 4. Treat the wider garden slider and landing as a separate option.'),
  sheet(3,'Same viewpoints',`<h1>What changes from option B</h1>
    <div class="comparison">
     ${photo('compact','before/turn','Previous &nbsp; / &nbsp; 12″ screen')}
     ${photo('compact','after/turn','Proposed &nbsp; / &nbsp; 24″ screen')}
    </div>
    <p>The deeper screen hides the toilet from this spot inside the doorway. You also see less of the tub.</p>
    <div class="comparison">
     ${photo('compact','before/linen','Previous &nbsp; / &nbsp; Floating shelf')}
     ${photo('compact','after/linen','Proposed &nbsp; / &nbsp; Linen and tableware storage')}
    </div>
    <p>The built-in takes about 5″ more depth than the shelf. About 46″ remains between the cabinet pull and the opposite wall line.</p>`,'The clearance is measured with drawers closed. Check the linen door swing, cabinet depths, switches and walking route on site before ordering.')
];
const style=`
 @page{size:1280px 940px;margin:0}*{box-sizing:border-box;padding:0;margin:0}
 body{font:20px/1.38 Arial,sans-serif;background:#fbfaf6;color:#183c33;print-color-adjust:exact;-webkit-print-color-adjust:exact}
 section{width:1280px;height:940px;padding:0 40px;position:relative;break-after:page}
 section:last-child{break-after:auto}
 header,footer{height:54px;display:flex;justify-content:space-between;align-items:center}
 header{border-bottom:1px solid #c6c9bd;font-size:14px;font-weight:bold;letter-spacing:1.7px;text-transform:uppercase}
 header span+span{color:#924726}footer{border-top:1px solid #c6c9bd;height:49px;position:absolute;bottom:0;left:40px;right:40px;font-size:16px;color:#465750}
 h1{font:normal 48px/1.04 Georgia,'Liberation Serif',serif;letter-spacing:-.035em;padding:18px 0}
 h3{font-size:23px;letter-spacing:-.022em;margin-bottom:3px;line-height:1.25}p{color:#384943}
 .pair,.wide,.comparison,.list{display:grid;grid-template-columns:1fr 1fr;gap:20px}
 .pair{grid-template-columns:620px 1fr;gap:24px}
 figure{position:relative;background:#e5e5df;overflow:hidden}img,svg{width:100%;display:block}svg{position:absolute;inset:0}
 .square{height:620px}.desc{padding-top:12px}.desc p,.right p{font-size:19px}
 .right{display:flex;flex-direction:column;gap:14px}
 .bath{height:312px}
 .bath img,.compact img,.buffet img{height:100%;object-fit:cover}
 .bath img{object-position:center 47%}
 .bath+.bath img{object-position:center 53%}
 figure span,figure b{position:absolute;top:13px;left:13px;color:white;background:#173e34ed;border-radius:4px;font-weight:bold;font-size:16px;padding:6px 11px;white-space:nowrap}
 .wide{grid-template-columns:576px 1fr;gap:30px;margin-top:18px}
 .house b{transform:translate(-50%,-50%);font-size:14px;padding:3px 7px;background:#1b342cdd}
 .house{height:795px}
 article{display:flex;flex-direction:column;justify-content:space-between;padding:4px 0}
 article h1{font-size:49px;padding:0}
 .buffet{height:365px}
 .list{padding-top:16px;border-top:1px solid #c6c9bd;gap:27px}
 .list p{font-size:19px}
 .compact{height:309px}
 .compact img{object-position:50% 100%}
 .s3 p{margin:9px 0 19px;font-size:19px}
 .s3 .comparison:last-of-type .compact img{object-position:50% 96%}
`;

async function main(){
  const pdf=path.join(root,'proposal.pdf');
  const html=path.join(root,'proposal.html');
  fs.mkdirSync(dest,{recursive:true});
  fs.writeFileSync(html,`<!doctype html><html lang="en"><meta charset="utf-8"><title>1095 W McKinley · Recommended plan</title><style>${style}</style><body>${content.join('')}</body></html>`);
  const browser=await puppeteer.launch({headless:'new',executablePath:process.env.TOUR_CHROME||'/usr/bin/google-chrome'});
  try{
    const page=await browser.newPage();
    await page.setViewport({width:1280,height:940,deviceScaleFactor:1.5});
    await page.goto(pathToFileURL(html).href);
    await page.evaluate(async()=>{
      await document.fonts.ready;
      await Promise.all([...document.images].map(im=>im.decode()));
      for(const s of document.querySelectorAll('section')){
        const gap=s.querySelector('footer').getBoundingClientRect().top-s.querySelector('main').getBoundingClientRect().bottom;
        if(gap<5||s.scrollWidth>1280) throw Error('Overflow in '+s.className+' gap '+gap);
      }
    });
    const names=['bath','house','comparison'];
    for(const [i,node] of (await page.$$('section')).entries()){
      await node.screenshot({path:path.join(dest,names[i]+'.jpg'),quality:95});
    }
    await page.pdf({path:pdf,printBackground:true,preferCSSPageSize:true});
  } finally {await browser.close()}
  execFileSync('gs',['-q','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dAutoFilterColorImages=false',
    '-dColorImageFilter=/DCTEncode','-dJPEGQ=93','-sOutputFile='+path.join(dest,'McKinley-proposal.pdf'),pdf]);
}
main().catch(e=>{console.error(e);process.exitCode=1});
