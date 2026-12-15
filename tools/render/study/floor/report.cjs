// Run from the repository root after drawings.sh. Reuse the live gallery's diagrams.
const puppeteer=require('puppeteer-core');
const path=require('node:path');
const fs=require('node:fs');
const {pathToFileURL}=require('node:url');
const out=path.resolve(__dirname,'../../../../assets/study/floor');
const cache=path.resolve(__dirname,'../../.cache/study/floor');
async function main(){
  fs.mkdirSync(cache,{recursive:true});
  const html=path.join(cache,'sheets.html');
  fs.writeFileSync(html,'<!doctype html><meta charset="utf-8"><base href="'+pathToFileURL(out).href+'/"><title>1095 W McKinley · December 9 floor plan review</title><script src="draw.js"></script><body></body>');
  const browser=await puppeteer.launch({executablePath:process.env.TOUR_CHROME||'/usr/bin/google-chrome'});
  try{
    const page=await browser.newPage();
    await page.setViewport({width:1260,height:990,deviceScaleFactor:1.5});
    await page.goto(pathToFileURL(html).href);
    await page.addStyleTag({content:`
      @page{size:1260px 990px;margin:0}
      *{box-sizing:border-box;margin:0;padding:0}
      body{color:#173f36;background:#faf9f5;font:20px/1.35 Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
      section{width:1260px;height:990px;position:relative;break-after:page;padding:0 40px}
      section:last-child{break-after:auto}
      header,footer{display:flex;justify-content:space-between;align-items:center}
      header{height:54px;font:bold 15px Arial,sans-serif;text-transform:uppercase;letter-spacing:1.5px;border-bottom:1px solid #c9d0c7}
      header span+span{color:#9b4127}
      footer{position:absolute;bottom:0;left:40px;right:40px;height:48px;border-top:1px solid #c9d0c7;font-size:15px;color:#52605a}
      h1{font:normal 46px/1.08 Georgia,serif;letter-spacing:-.03em;margin:14px 0 6px}
      p{color:#324e46}
      .row{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:17px}
      figure{border:1px solid #d3d5cc;border-radius:8px;background:#fffef9}
      figcaption{font-size:20px;font-weight:bold;padding:11px 14px;border-bottom:1px solid #d3d5cc}
      figcaption span{background:#a84227;color:white;font-size:14px;font-weight:bold;padding:5px 10px;margin-right:12px;display:inline-block;text-transform:uppercase;letter-spacing:1.3px;border-radius:4px}
      figure+figure span{background:#00674f}
      svg{display:block;width:100%;height:538px}
      .facts{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin:16px 0 0}
      h3{font-size:20px;line-height:1.2;margin-bottom:4px}
      .facts p{font-size:17px;line-height:1.32}
      .map{display:grid;grid-template-columns:630px 1fr;gap:29px;align-items:center;margin-top:22px}
      .map svg{height:835px;background:white}
      .map article>div{border-top:1px solid #c9d0c7;margin-top:22px;padding-top:19px}
      .map article h3{font-size:23px}
      .map article h1{font-size:52px}
      .photos img{display:block;width:100%;height:607px;object-fit:cover;border-radius:7px}
      .photos h3{font-size:23px;margin-top:12px}
      .photos p{font-size:19px}
      .rooms{grid-template-columns:542px 1fr;gap:32px}
      .rooms img{height:732px}
      .rooms article img{height:321px}
      .rooms article h3{font-size:19px;margin:7px 0 16px}
      .widths img{height:auto}
      .widths h3{font-size:22px}
      .widths div:first-child h3{color:#9b4127}
    `});
    await page.evaluate(async()=>{
      const {studies,map,picks,suiteViews}=window.McKinleyPlans;
      const frame=(key,body,topic,no)=>'<section id="'+key+'"><header><span>1095 W McKinley &nbsp; / &nbsp; Floor plan review</span><span>'+topic+' &nbsp; · &nbsp; 0'+no+' / 07</span></header><main>'+body+'</main><footer><span>Source &nbsp; · &nbsp; HW Architecture, December 9, 2026 &nbsp; / &nbsp; A2.1</span><span>Design study &nbsp; · &nbsp; Verify dimensions and construction details on site.</span></footer></section>';
      const start='<div class="map">'+map()+'<article><h1>Three decisions for the remodel</h1><p>The numbers mark the areas studied on your architect’s actual floor plan. Each comparison uses the same scale on both sides.</p>'+
        picks.map(([name,n],i)=>'<div><h3>'+(i+1)+' &nbsp; '+name+'</h3><p>'+n+'</p></div>').join('')+'</article></div>';
      document.body.innerHTML=frame('map',start,'Whole house',1)+studies.map((s,i)=>{
        const pair=[false,true].map(a=>'<figure><figcaption><span>'+(i===0?(a?'New':'Earlier'):(a?'After':'Before'))+'</span>'+(a?s.b:s.a)+'</figcaption>'+s.draw(a)+'</figure>').join('');
        const notes=[['What you gain',s.note],['What you give up',s.trade],['Before committing',s.check]].map(([t,n])=>'<div><h3>'+t+'</h3><p>'+n+'</p></div>').join('');
        return frame(s.id,'<h1>'+s.title+'</h1><p>'+s.subtitle+'</p><div class="row">'+pair+'</div><div class="facts">'+notes+'</div>',s.short,i+2);
      }).join('');
      const photo=key=>'<img src="../suite/'+key+'.webp">';
      const views='<h1>Inside the closet and toilet room</h1><p>The closet doubles as the passage to the bathroom. A separate tall cabinet by the bedroom door holds long clothes.</p>'+
        '<div class="row photos">'+suiteViews.slice(0,2).map(([key,title,note])=>'<div>'+photo(key)+'<h3>'+title+'</h3><p>'+note+'</p></div>').join('')+'</div>';
      const rooms='<h1>How the rooms connect</h1><p>'+suiteViews[2][2]+'</p><div class="row photos rooms">'+photo('plan')+
        '<article>'+photo('entry')+'<h3>From the closet toward the vanity and shower</h3>'+photo('reverse')+'<h3>Looking back at the closet on the left and toilet room on the right</h3></article></div>';
      const widths='<h1>Six more inches on each side</h1><p>Both rooms use the same toilet, camera position and finishes. Look at the space between the toilet and the side walls.</p>'+
        '<div class="row photos widths"><div>'+photo('width36')+'<h3>Earlier &nbsp; · &nbsp; 3′ × 5′ &nbsp; / &nbsp; 15 sq ft</h3><p>18″ from the toilet centerline to each side wall</p></div>'+
        '<div>'+photo('width48')+'<h3>New &nbsp; · &nbsp; 4′ × 5′ &nbsp; / &nbsp; 20 sq ft</h3><p>24″ from the toilet centerline to each side wall</p></div></div>';
      document.body.insertAdjacentHTML('beforeend',frame('views',views,'Primary suite',5)+frame('rooms',rooms,'Primary suite',6)+frame('width',widths,'Primary suite',7));
      const img=new Image();img.src='A2.1.png';await img.decode();await document.fonts.ready;
      await Promise.all([...document.images].map(i=>i.decode()));
      for(const s of document.querySelectorAll('section')){
        if(s.querySelector('main').getBoundingClientRect().bottom+4>s.querySelector('footer').getBoundingClientRect().top) throw Error('Overflow on '+s.id);
      }
    });
    for (const id of ['map','suite','office','kitchen','views','rooms','width']) {
      await (await page.$('#'+id)).screenshot({path:path.join(out,id+'.png')});
    }
    await page.pdf({path:path.join(out,'McKinley-floor-plan.pdf'),preferCSSPageSize:true,printBackground:true});
  }finally{await browser.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1});
