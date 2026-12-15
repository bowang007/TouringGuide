// The live review and the printed boards share the same geometry and captions.
const p=require('puppeteer-core'), fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url'),{execFileSync}=require('node:child_process');
const out=path.resolve(__dirname,'../../../../assets/study/five'),tmp=path.resolve(__dirname,'../../.cache/study/five');
async function report(){
 const html=path.join(tmp,'sheets.html');
 fs.writeFileSync(html,'<!doctype html><meta charset="utf-8"><base href="'+pathToFileURL(out).href+'/"><title>McKinley | A home for the next five years</title><link rel="stylesheet" href="review.css"><script src="../floor/draw.js"></script><script src="plan.js"></script><script src="review.js"></script><body class="next"></body>');
 const browser=await p.launch({executablePath:process.env.TOUR_CHROME||'/usr/bin/google-chrome'});
 try{
  const pg=await browser.newPage();
  await pg.setViewport({width:1300,height:1000,deviceScaleFactor:1.45});
  await pg.goto(pathToFileURL(html).href);
  await pg.addStyleTag({content:`
    @page{size:1300px 1000px;margin:0}
    *{box-sizing:border-box;margin:0;padding:0}
    body{background:#faf9f4;color:#173f36;font:19px/1.34 Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
    article{width:1300px;height:1000px;padding:0 40px;break-after:page;position:relative}
    article:last-child{break-after:auto}
    header,footer{display:flex;align-items:center;justify-content:space-between;font:bold 15px Arial,sans-serif;letter-spacing:1.25px;text-transform:uppercase;height:53px;border-bottom:1px solid #cdd5ce}
    header span+span{color:#a24327}
    footer{position:absolute;bottom:0;left:40px;right:40px;border:0;border-top:1px solid #cdd5ce;font:15px Arial;color:#4b665c;letter-spacing:0;text-transform:none;height:48px}
    h1{font:normal 47px/1.09 Georgia,serif;letter-spacing:-1px;margin:14px 0 6px}
    .next p{font:19px/1.35 Arial;color:#334e47}
    .next h2,.next h3{font:bold 22px/1.16 Arial,sans-serif}
    .next .frame>div{height:565px}
    .next .frame figcaption{font:bold 19px Arial}
    .next .frame:only-child{grid-column:auto}
    .next .brief{margin:15px 0;gap:24px}
    .brief p,.lookbook p,.point p{font-size:17px}
    .brief h3{font-size:19px}
    .listing{display:grid;grid-template-columns:534px 1fr;gap:33px;margin-top:16px;align-items:center}
    .listing .houseMap{border:0}
    .listing .point{padding:12px 0 11px;border-top:1px solid #cdd5ce}
    .listing .point h2{font-size:20px}
    .listing h1{font-size:41px;margin-top:0}
    .listing .point span{font-size:18px;width:31px;height:31px}
    .listing .houseMap button{width:35px;height:35px;font-size:19px}
    .pairPage .frame>div{height:718px}
    .planPair,.lookbook{margin-top:15px;gap:19px}
    .lookbook{grid-template-columns:1fr 1fr;align-items:stretch}
    .lookbook figcaption{padding:12px 16px}
    .lookbook a img{height:501px;object-fit:cover}
    .lookbook figure{border:0;background:transparent}
    .lookbook a{border-radius:9px;overflow:hidden}
    .lookbook h2{font-size:23px}
    .feature{display:grid;grid-template-columns:493px 1fr;gap:22px;margin-top:14px}
    .feature>img{height:733px;width:100%;object-fit:contain}
    .feature .lookbook{grid-template-columns:1fr;margin:0;gap:10px}
    .feature .lookbook a img{height:324px;object-position:50% 48%}
    .feature .lookbook figcaption{padding:6px 0}
    .feature .lookbook h2{font-size:18px}
    .feature .lookbook p{display:none}
    .grid .lookbook{gap:19px 22px}
    .grid .lookbook img{height:264px}
    .grid .lookbook figure#room-laundry img{object-fit:contain;background:#e4e3d8}
    .grid .lookbook figcaption{padding:9px 0 2px}
    .grid .lookbook h2{font-size:21px;margin:0 0 4px}
    .detail .lookbook img{height:609px;object-fit:cover}
    .detail .lookbook figcaption{padding-left:0}
    .steps{max-width:none;margin:26px 0 16px}.steps section{padding:10px 0;border-color:#cdd5ce}
    .steps p,.next .evidence p{font-size:18px}
    .evidence{max-width:none;margin:12px 0;padding:19px 24px;background:#e9eee7}
    .newLink{color:#155648;font-size:17px}
  `});
  const ids=await pg.evaluate(async()=>{
    const {plans,mark,notes,facts,asset,pdf,images,map,targets,item,figure,market,guide,evidence,confirm}=window.NextHome;
    const boards=[];
    const headline=(a,b)=>'<h1>'+a+'</h1><p>'+b+'</p>';
    const photo=k=>'<img src="'+asset(k)+'" alt="">';
    const add=(id,name,html,cls='')=>boards.push({id,name,html,cls});
    const pictures=ks=>'<div class="lookbook">'+ks.map(figure).join('')+'</div>';
    const grid=(id,name,h,t,imgs)=>add(id,name,headline(h,t)+pictures(imgs),'grid');
    const detail=(id,name,h,t,imgs)=>add(id,name,headline(h,t)+pictures(imgs),'detail');
    add('house','Whole house','<div class="listing">'+map()+'<div><h1>Eight changes for McKinley</h1>'+targets.map(item).join('')+'</div></div>');
    add('suite','Primary suite',headline('An open corner beside the vanity','The toilet faces the shower with no divider on either side. Both sinks move 18″ toward the far wall.')+'<div class="planPair">'+plans('pair')+'</div>'+facts());
    add('views','Primary suite',headline('From the entry to the shower','The vanity ends at the cabinet. The space between the sinks, toilet and shower is completely open.')+
       '<div class="feature">'+photo('open')+pictures(['bath','across'])+'</div>');
    detail('storage','Primary suite','The same view from the entrance','The toilet is visible beside the vanity on the left. The 58″ tub and the 62″ × 48″ walk-in shower stay in place.',['previous-bath','bath']);
    grid('fixtures','Primary suite','Facing the shower','Check splash, floor slopes, waterproofing and both drain locations with the architect. The slot drain is shown for discussion.',['angle','seated','basins','shower']);
    add('compare','Whole house',headline('From the architect’s remodel to the new plan','Both models use the same scale. The garden is at the top. The revised model includes the optional rear opening and patio.')+
       '<div class="planPair">'+mark('December 9 · A2.1 model',photo('original'),false)+mark('Proposed · Same house footprint',photo('property'),true)+'</div>','pairPage');
    grid('arrival','Entry and hall','Put storage where daily routines happen','The foyer handles shoes and bags. A tall hall cabinet and drawers serve the kitchen. Store linens beside the shared bath.',['foyer','laundry','hall','family']);
    detail('bedrooms','Front bedrooms','Keep both front rooms useful','Retain Bath 2, the bedroom closets and the bay wall. The office can accommodate an overnight guest without shrinking the front suite.',['office','bay']);
    grid('living','Kitchen and garden','A clearer route from kitchen to garden','Keep the window sink and range. Move only the island, stools and pendants in the kitchen. Price the garden work as an option.',['hub','dining','out','terrace']);
    add('priorities','Resale planning',headline('Priorities for the next five years',market)+'<div class="steps">'+guide()+'</div><div class="evidence"><h2>National research behind the priorities</h2>'+evidence()+'</div>');
    document.body.innerHTML=boards.map(({id,name,html,cls},i)=>'<article id="'+id+'" class="'+cls+'"><header><span>1095 W McKinley &nbsp; / &nbsp; Design review</span><span>'+name+' &nbsp; · &nbsp; '+String(i+1).padStart(2,'0')+' / '+boards.length+'</span></header><div class="paper">'+html+'</div><footer><span>Based on HW Architecture · A2.1 · December 9, 2026</span><span>Design concept &nbsp; / &nbsp; Confirm dimensions, structure and services with the architect.</span></footer></article>').join('');
    await Promise.all([...document.images].map(i=>i.decode()));await document.fonts.ready;
    const overflow=[...document.querySelectorAll('article')].map(a=>[a.id,a.querySelector('.paper').getBoundingClientRect().bottom-a.querySelector('footer').getBoundingClientRect().top]);
    if(overflow.some(([id,n])=>n>-3)) throw Error('Check sheet height '+JSON.stringify(overflow));
    return boards.map(a=>a.id);
  });
  for(const id of ['house','suite','views','living','compare','storage','fixtures'])await (await pg.$('#'+id)).screenshot({path:path.join(out,id+'.png')});
  const dest=await pg.evaluate(()=>window.NextHome.pdf);
  const work=path.join(tmp,'pages.pdf');
  await pg.pdf({path:work,printBackground:true,preferCSSPageSize:true});
  execFileSync('gs',['-q','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-dAutoFilterColorImages=false','-dColorImageFilter=/DCTEncode','-dJPEGQ=94','-dDownsampleColorImages=true','-dColorImageResolution=180','-sOutputFile='+path.join(out,dest),work]);
  console.log(ids.length+' sheets · '+dest);
 }finally{await browser.close()}
}
report().catch(err=>{console.error(err);process.exitCode=1});
