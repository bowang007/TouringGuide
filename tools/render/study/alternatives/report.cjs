// Compose the plan drawings and matched interior views from the local scenes.
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const {pathToFileURL} = require('node:url');
const puppeteer = require('puppeteer-core');
const work = path.resolve(__dirname,'../../.cache/study/alternatives');
const dest = path.resolve(__dirname,'../../../../assets/study/alternatives');
const dim = require(path.join(work,'review.json'));
const first = require(path.join(work,'../primary/primary.json'));
const num = n => Math.round(n)+'″';
const glassA = num(first.across_aisle), glassB = num(dim.aisle);
const changes = num(dim.aisle-first.across_aisle);
const src = (ver, shot) => ver==='open' ? pathToFileURL(path.join(dest,'../primary/option/'+shot+'.webp')).href : ver+'/'+shot+'.png';
const photo = (ver,shot)=>`<img src="${src(ver,shot)}" alt="">`;
const pages = [];
function board(key,name,content,note='Concept dimensions are approximate. Confirm details with the architect before construction.') {
  pages.push({key, content:`<section class="${key}">
    <header><span>1095 W McKinley &nbsp; / &nbsp; Design study</span><span>${name} &nbsp; · &nbsp; 0${pages.length+1} / 06</span></header>
    <main>${content}</main><footer><span>${note}</span><span>December 2026</span></footer>
  </section>`});
}
const svg = s=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" aria-hidden="true">${s}</svg>`;
const stroke = d=>`<path stroke="#23362a" stroke-width="9" fill="none" d="${d}"/><path stroke="#fff" stroke-width="4.5" fill="none" d="${d}"/>`;
const measure = (l,r,y)=>stroke(`M${l} ${y}H${r} M${l} ${y-19}v38 M${r} ${y-19}v38`);
function annotation(ver) {
  const a = ver==='open', c=ver==='row';
  const tint=c?'#7c462f':a?'#344946':'#0b4c3e';
  const tag=(x,y,label,w)=>`<rect x="${x-w/2}" y="${y-33}" width="${w}" height="66" rx="8" fill="${tint}" fill-opacity=".94"/>
   <text x="${x}" y="${y+13}" font-size="38" font-weight="600" text-anchor="middle" fill="white">${label}</text>`;
  const xx=a?423:370;
  const panes=c?'M683 469V985':a?'M12 575H421 M421 842V985':'M12 575H369 M369 840V985 M353 838V983 M337 833V977';
  const glass=`<path d="${panes}" stroke="#e8fcfa" fill="none" stroke-width="12"/><path d="${panes}" stroke="#176578" fill="none" stroke-width="6"/>`;
  const entry=tag(834,87,'Entry',149);
  if (c) return svg(glass+entry + tag(338,238,'77″ vanity',220) + tag(159,690,'Toilet',148)+tag(445,683,'58″ tub',177)+
    tag(835,721,'36 × 60″',199)+tag(835,794,'Shower',171)+
    measure(587,682,782)+stroke('M635 778V691')+tag(635,641,'11″',106));
  return svg(glass+entry+tag(146,392,'58″ tub',176)+tag(487,302,'Toilet',148)+tag(874,651,'77″ vanity',226)+
    tag(a?205:179,718,a?'48 × 48″':'42 × 48″',203)+tag(a?205:179,791,'Shower',171)+
    measure(xx,815,871)+tag((xx+815)/2,871,(a?glassA:glassB)+' aisle',207)+
    stroke(`M${xx+150} 680 H${xx-55}l26 -20 M${xx-55} 680 l26 20`));
}
function option(ver, id, title, label, measure, body) {
  return `<div class="column ${ver}">
   <div class="optTitle"><i>${id}</i><h2>${title}</h2></div>
   <figure class="square">${photo(ver,'plan')}${annotation(ver)}</figure>
   <h4>${label}</h4><h3>${measure}</h3><p>${body}</p>
  </div>`;
}
board('bath-options','Primary bathroom',`<h1>Three ways to fit all four fixtures</h1>
  <p class="intro">Each plan fits the same 9′6″ × 9′5″ room with a soaking tub, a walk-in shower, two sinks and a toilet.</p>
  <div class="options">
   ${option('open','A','Open walk-in','For a doorless shower',num(first.opening)+' shower entry','The largest shower has two fixed glass panels and no door to swing. Check where spray will land near the vanity.')}
   ${option('updated','B','Sliding glass','My pick for two people',num(dim['stacked entry'])+' shower entry','Three glass panels stack at one end. You gain '+changes+' in front of the sinks and better splash control. Allow for a low track at the entry.')}
   ${option('row','C','Centered tub','Earlier layout · Rev 18','60″ long shower','The tub faces the entry and the sinks sit beside the door. Only 11″ separates the tub from the glass, making side access awkward.')}
  </div>`, 'Blue lines mark shower glass. Shower sizes are nominal. Aisles run from the glass to the vanity. C changes the window and plumbing.');
// The plan camera in render.py is centered at (19.71, 26) and shows 43.2 feet across.
function house(ver,annotated=false) {
  const pt = (x,z)=>'left:'+(50+(x-19.71)*100/43.2)+'%;top:'+(50+(z-26)*100/59.62)+'%';
  const route = [[18.65,45.3],[18.65,23.5],[19.1,21.6],[23.63,18.5],[24.24,17],[24.24,10.5],[25.48,6],[25.48,.7]];
  const line=route.map(([x,z])=>[500+(x-19.71)*1000/43.2,690+(z-26)*1000/43.2].join(',')).join(' ');
  const travel = `<svg viewBox="0 0 1000 1380"><polyline points="${line}" fill="none" stroke="#fefbf3" stroke-width="8" stroke-linejoin="round"/>
   <polyline points="${line}" fill="none" stroke="#145242" stroke-width="4" stroke-dasharray="12 8" stroke-linejoin="round"/>
   <path d="M634 83l-13 26h26Z" fill="#145242" stroke="white" stroke-width="2"/></svg>`;
  const tags = [[5.5,6.6,'Primary'],[16.86,6.6,'Bedroom 2'],[7,46.6,'Bedroom 3'],[6,32.35,ver==='updated'?'Office / guest':'Bedroom 4'],
    [35.45,5.65,'Living'],[30.2,14.05,'Dining'],[29.5,23,'Kitchen'],[30.9,40,'Garage'],[18.51,48.89,'Entry'],[7.7,39.1,'Bath']];
  const dots = [[16.1,39.1],[14.87,30.29],[12.98,23.85],[5.74,23.73],[24.15,14.08],[29.04,.25]];
  if(!annotated) tags.push([5.12,23.65,'Primary bath'],[12.67,23.84,'Bath']);
  return `<figure class="whole">${photo(ver,'house')}${annotated?travel:''}
    ${tags.map(([x,z,t])=>`<b style="${pt(x,z)}">${t}</b>`).join('')}
    ${annotated?dots.map(([x,z],i)=>`<i style="${pt(x,z)}">${i+1}</i>`).join(''):''}</figure>`;
}
const rec=(n,title,s)=>`<div class="rec"><i>${n}</i><div><h3>${title}</h3><p>${s}</p></div></div>`;
board('house-plan','Proposed floor plan',`<div class="houseLayout">${house('updated',true)}
 <article><h1>A clear path to the garden</h1>
 <p class="intro">Keep the bedrooms together and the kitchen open to the living room. The dotted line follows the walk from the front door to the yard.</p>
 ${rec(1,'Give the foyer a purpose','Replace the console with a 44″ bench and a 20″ cabinet. The walkway stays about '+num(dim['foyer to art'])+' wide at its narrowest.')}
 ${rec(2,'Reverse the laundry hinge','Let the open door rest along the wall, away from the garage door swing. Keep the machines in place.')}
 ${rec(3,'Give the shared bath 6″ more width','Center the toilet with 16½″ to each side. The hall narrows to 62″ and the linen cabinet to 16″.')}
 ${rec(4,'Keep the primary bath fixtures in place','Use option B for a '+glassB+' aisle. Two pocket doors free up the approach. The short oak screen gives partial privacy.')}
 ${rec(5,'Leave the ends of the table open','Seat six on the long sides for a 44″ route past the table. Move the coffee table 8″ away from the sofa.')}
 ${rec(6,'Price a wider garden door separately','Combine the back door and the window beside it in one slider with a '+num(dim['slider open'])+' opening. Widen the landing to match.')}
 </article></div>`,'The rear garden is at the top. The house footprint stays the same. Bedroom 4 doubles as an office and an occasional guest room.');
function shot(ver,view,label,caption,insert='') {
 return `<div><figure class="scene ${view}">${photo(ver,view)}<b>${label}</b>${insert}</figure><p>${caption}</p></div>`;
}
function gallery(id,scope,title,blocks,note) {
 board(id,scope,`<h1>${title}</h1><div class="gallery">${blocks}</div>`,note);
}
gallery('bath-views','Primary bathroom · Interiors','How the three baths feel from inside',
  shot('open','entry','A &nbsp; / &nbsp; Fixed glass','The 48″ square footprint gives you the most room to shower. The opening faces the vanity.')+
  shot('updated','entry','B &nbsp; / &nbsp; Sliding panels','The 42″ × 48″ enclosure is shown closed. The panels stack at the towel end when you enter.')+
  shot('row','row','C &nbsp; / &nbsp; View from the entry','The centered tub draws your eye, but the toilet and the shower screen crowd its sides.')+
  shot('row','row_sinks','C &nbsp; / &nbsp; View back to the sinks','The vanity stretches across the entry wall. This version moves the plumbing and changes the window.'),
  'For A and B, check splash, floor slope, waterproofing and pocket door framing. For B, confirm the clear opening with the glass supplier.');
board('house-comparison','Whole house · Same scale',`<div class="paired">
  <div><h2>December 9 plan</h2>${house('original')}</div>
  <div><h2>Proposed plan with bath B</h2>${house('updated')}</div>
 </div>`, 'Both views face the rear garden. Compare the path past the table, both center bathrooms, the laundry door and the front hall.');
gallery('living-views','Living and dining','Make the garden easier to reach',
  shot('original','garden','December 9 &nbsp; / &nbsp; Rear door','A 32″ hinged door and a fixed window look out over the yard. The door swings into the living room.')+
  shot('updated','garden','Proposed &nbsp; / &nbsp; Garden slider','The sliding panel gives about '+num(dim['slider open'])+' of clear opening. The separate window beside the chair stays.')+
  shot('original','kitchen','December 9 &nbsp; / &nbsp; Eight places','The chair at the near end of the table leaves about 35″ to the wall, just where people turn toward the garden.')+
  shot('updated','kitchen','Proposed &nbsp; / &nbsp; Six places','Keep the 7′ table and move the tree. The open end leaves 44″ to the wall. Bring the two chairs back for a party.'),
  'Try six chairs first. Price the slider separately after checking the header, threshold, drainage and change in level at the landing.');
const doorMap=(orig)=>`<span class="laundLabel">Laundry</span><span class="garageLabel">Garage</span>${
 orig?'<span class="flag gap">Narrow gap</span>':'<span class="flag parked">Door parked</span>'}`;
gallery('foyer-views','Foyer and laundry','Put the long hall to work',
  shot('original','foyer','December 9 &nbsp; / &nbsp; Front hall','The console holds keys and small items. There is nowhere to sit while taking off shoes.')+
  shot('updated','foyer','Proposed &nbsp; / &nbsp; Entry storage','The 64″ built-in adds a seat, two drawers, bag pegs and a tall cabinet. The narrowest passage is about '+num(dim['foyer to art'])+'.')+
  shot('original','laundry','December 9 &nbsp; / &nbsp; Both doors at 90°','The two open doors nearly meet. Someone entering from the garage has to wait or move a door.',doorMap(true))+
  shot('updated','laundry','Proposed &nbsp; / &nbsp; Laundry door at 170°','Move the laundry hinges to the other jamb. The parked door projects about '+num(dim['laundry leaf projection'])+' into the hall.',doorMap(false)),
  'Both overhead views hold the garage door at 90°. Check the laundry handle, trim, stops and appliance access before changing the hinge.');
const style = `
  @page{size:1280px 940px;margin:0}
  *{box-sizing:border-box;margin:0;padding:0}
  :root{--ink:#163a32;--green:#155343;--gold:#904527;--line:#c6c9bd;--paper:#fbfaf6}
  body{width:1280px;background:var(--paper);color:var(--ink);font-family:Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  section{width:1280px;height:940px;position:relative;padding:0 41px;break-after:page;background:var(--paper)}
  section:last-child{break-after:auto}
  header,footer{height:53px;display:flex;align-items:center;justify-content:space-between}
  header,h4,footer span:last-child{font-size:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase}
  header{border-bottom:1px solid var(--line)}
  header span:last-child,h4{color:var(--gold)}
  footer{position:absolute;bottom:0;left:41px;right:41px;border-top:1px solid var(--line);font-size:15px;color:#445a53;height:48px}
  footer span:last-child{font-size:12px}
  h1,h2{font-family:Georgia,'Liberation Serif',serif;font-weight:normal;letter-spacing:-.035em;line-height:1.06}
  h1{font-size:49px;padding:17px 0 9px}
  h2{font-size:34px}h3{font-size:23px;line-height:1.2;font-weight:600;letter-spacing:-.02em;}
  p{font-size:20px;line-height:1.39;color:#354943}
  .intro{font-size:21px;line-height:1.35}
  .options,.gallery,.paired,.houseLayout{display:grid;gap:21px;grid-template-columns:repeat(3,1fr)}
  .options{margin-top:26px}
  .column{border-top:3px solid #687f78;color:#344946}
  .column.updated{border-color:#155343;color:var(--green)}
  .column.row{border-color:var(--gold);color:var(--gold)}
  .column .optTitle{display:flex;align-items:center;gap:12px;margin:16px 0 13px}
  i{font:600 20px Arial,sans-serif;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;background:#344946;color:white}
  .row i,.rec i,.whole i {background:var(--gold)}.updated i {background:var(--green)}
  .column h4{font-size:14px;letter-spacing:1.5px;margin:18px 0 6px;color:inherit}
  .column h3{font-size:25px;margin-bottom:7px}
  .column p{font-size:20px}
  figure{position:relative;overflow:hidden;background:#ece8df}
  img,svg{display:block;width:100%}
  svg{position:absolute;inset:0}
  .square{aspect-ratio:1}
  .whole{aspect-ratio:1 / 1.38}
  .whole b,.whole i{position:absolute;transform:translate(-50%,-50%);white-space:nowrap}
  .whole b{font:bold 14px Arial,sans-serif;letter-spacing:.1px;padding:4px 8px;border-radius:4px;background:#1c342dda;color:white}
  .whole i{border:2px solid white;width:31px;height:31px;font-size:18px;box-shadow:0 1px 5px #0005}
  .houseLayout{grid-template-columns:579px 1fr;gap:34px;padding-top:19px}
  .houseLayout article{display:flex;flex-direction:column;justify-content:space-between;padding:3px 0}
  .houseLayout h1{font-size:47px;padding:0}
  .houseLayout .intro{font-size:20px}
  .rec{display:grid;grid-template-columns:32px 1fr;gap:12px;border-top:1px solid var(--line);padding-top:12px}
  .rec h3{font-size:22px;line-height:1.16;margin-bottom:5px}
  .rec i{width:30px;height:30px;font-size:17px}
  .rec p{font-size:19px;line-height:1.28}
  .paired{grid-template-columns:repeat(2,551px);gap:37px;justify-content:center;padding-top:10px}
  .paired h2{text-align:center;font-size:35px;padding-bottom:10px}
  .gallery{grid-template-columns:repeat(2,1fr);row-gap:14px;margin-top:7px}
  .gallery p{font-size:19px;line-height:1.28;margin-top:7px}
  .scene{height:304px}
  .scene img{width:100%;height:100%;object-fit:cover}
  .scene b,.scene span{position:absolute;top:13px;left:13px;color:white;background:#193e35ed;border-radius:4px;font-size:16px;letter-spacing:.2px;padding:7px 13px}
  .scene.foyer img{object-position:center 85%}
  .scene.laundry img{object-position:center 55%}
  .scene span{font-size:14px;padding:4px 9px;background:#222e29dc}
  .scene .laundLabel{top:130px;left:10px}
  .scene .garageLabel{top:130px;left:auto;right:10px}
  .scene.laundry b{left:auto;right:13px}
  .scene .flag{background:#944427;left:244px;top:145px}
  .scene .flag:after{content:'';position:absolute;left:50%;top:100%;height:45px;border-left:2px solid #944427}
  .scene .parked{top:59px;left:195px;background:var(--green)}
  .scene .parked:after{top:50%;height:0;left:-53px;width:53px;border:0;border-top:2px solid #155343}
`;
async function main(){
 fs.mkdirSync(dest,{recursive:true});
 const html=path.join(work,'boards.html'),pdf=path.join(work,'boards.pdf');
 fs.writeFileSync(html,`<!doctype html><html lang="en"><meta charset="utf-8"><title>1095 W McKinley · Layout options</title><style>${style}</style><body>${pages.map(p=>p.content).join('')}</body></html>`);
 const browser=await puppeteer.launch({headless:'new',executablePath:process.env.TOUR_CHROME || '/usr/bin/google-chrome'});
 try{
   const page = await browser.newPage();
   await page.setViewport({width:1280,height:940,deviceScaleFactor:1.5});
   await page.goto(pathToFileURL(html).href);
   await page.evaluate(async()=>{
     await Promise.all([...document.images].map(img=>img.decode()));
     await document.fonts.ready;
     for (const sec of document.querySelectorAll('section')){
       const gap=sec.querySelector('footer').getBoundingClientRect().top-sec.querySelector('main').getBoundingClientRect().bottom;
       if (gap<4 || sec.scrollWidth>1280) throw Error('Overflow on '+sec.className+' gap '+gap+' width '+sec.scrollWidth);
     }
   });
   const nodes=await page.$$('section');
   for (let i=0;i<nodes.length;i++) await nodes[i].screenshot({path:path.join(dest,pages[i].key+'.jpg'),quality:95});
   await page.pdf({path:pdf,printBackground:true,preferCSSPageSize:true});
   // Keep the full frames available separately for switching views and zooming.
   const views=path.join(dest,'views');
   fs.mkdirSync(views,{recursive:true});
   const paths=await page.evaluate(()=>[...new Set([...document.images].map(img=>img.getAttribute('src')).filter(p=>p.endsWith('.png')))]);
   for (const file of paths){
     const encoded=await page.evaluate(async (data)=>{
       const frame=new Image();
       frame.src='data:image/png;base64,'+data;
       await frame.decode();
       const canvas=document.createElement('canvas');
       canvas.width=frame.naturalWidth;
       canvas.height=frame.naturalHeight;
       canvas.getContext('2d').drawImage(frame,0,0);
       return canvas.toDataURL('image/webp',.92).split(',')[1];
     },fs.readFileSync(path.join(work,file),'base64'));
     fs.writeFileSync(path.join(views,file.replace('/','-').replace('.png','.webp')),Buffer.from(encoded,'base64'));
   }
 } finally {await browser.close()}
 execFileSync('gs',['-q','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dAutoFilterColorImages=false',
    '-dColorImageFilter=/DCTEncode','-dJPEGQ=93','-sOutputFile='+path.join(dest,'McKinley-options.pdf'),pdf]);
}
main().catch(e=>{console.error(e);process.exitCode=1});
