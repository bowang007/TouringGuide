const puppeteer=require('puppeteer-core');
const fs=require('node:fs');
const path=require('node:path');
const work=path.resolve(__dirname,'../../.cache/study/openbath/render');
const dest=path.resolve(__dirname,'../../../../assets/study/openbath');

async function run(){
  fs.mkdirSync(dest,{recursive:true});
  const browser=await puppeteer.launch({executablePath:process.env.TOUR_CHROME||'/usr/bin/google-chrome'});
  try{
    const page=await browser.newPage();
    for (const key of fs.readdirSync(work).filter(f=>f.endsWith(".png")).map(f=>path.basename(f,".png"))) {
      const data=await page.evaluate(async source=>{
        const img=new Image();
        img.src='data:image/png;base64,'+source;
        await img.decode();
        const canvas=document.createElement('canvas');
        canvas.width=img.naturalWidth;
        canvas.height=img.naturalHeight;
        canvas.getContext('2d').drawImage(img,0,0);
        return canvas.toDataURL('image/webp',.94).split(',')[1];
      },fs.readFileSync(path.join(work,key+'.png'),'base64'));
      fs.writeFileSync(path.join(dest,key+'.webp'),Buffer.from(data,'base64'));
    }
  }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});
