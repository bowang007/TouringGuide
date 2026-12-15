'use strict';
const { suite, assert, config } = require('./lib/harness');
const { test } = suite(__filename);
const url = config.base + 'assets/study/';
const rooms = ['dining', 'living', 'bath', 'suite', 'office', 'bay'];

async function rendered(s, mode) {
  await s.waitFor(view => {
    const canvas = document.querySelector('#view');
    return canvas && !canvas.hidden && canvas.width > 300 && document.querySelector('#status').hidden &&
      document.querySelector('[data-mode="' + view + '"]').getAttribute('aria-pressed') === 'true';
  }, { timeout: 20000, what: mode + ' rendered' }, mode);
}

// Check the actual drawing buffer. A successful fetch alone can still give a blank WebGL frame.
async function signature(s) {
  const result = await s.page.evaluate(() => {
    const canvas = document.createElement('canvas');
    canvas.width = 90;
    canvas.height = 60;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(document.querySelector('#view'), 0, 0, 90, 60);
    const pixels = ctx.getImageData(0, 0, 90, 60).data;
    return [new Set(pixels).size, pixels.reduce((acc, value) => ((acc * 31) ^ value) | 0, 0)];
  });
  assert.ok(result[0] > 80, 'image should contain detail');
  return result[1];
}

test('The study opens from the original tour and shows six matched pairs without downloading a model', async s => {
  await s.open();
  const page = s.page;
  await Promise.all([page.waitForNavigation(), page.click('#landing .study-link')]);
  await page.waitForSelector('[data-room="office"]');
  const start = s.log.requests.length;
  for (const id of rooms) {
    await page.click('[data-room="' + id + '"]');
    for (const plan of ['original', 'option']) {
      await page.click('[data-plan="' + plan + '"]');
      const result = await page.$eval('#photo', async image => {
        await image.decode();
        return [image.getAttribute('src'), image.naturalWidth, image.naturalHeight];
      });
      assert.deepEqual(result, [plan + '/' + id + '.webp', 1800, 1200]);
    }
  }
  assert.ok(!s.log.requests.slice(start).some(u => /\.glb|\/panos\//.test(u)));
  await s.shot('bay');
});

test('All 12 study panoramas render and toggling plans preserves a rotated view', async s => {
  const page = s.page;
  await page.goto(url + '?view=pano');
  await rendered(s, 'pano');
  const images = new Set();
  for (const id of rooms) {
    await page.click('[data-room="' + id + '"]');
    for (const plan of ['option', 'original']) {
      await page.click('[data-plan="' + plan + '"]');
      await rendered(s, 'pano');
      images.add(await signature(s));
    }
  }
  assert.equal(images.size, 12);
  const before = await signature(s);
  await page.focus('#view');
  await page.keyboard.press('ArrowLeft');
  await page.waitForFunction(() => new Promise(resolve => requestAnimationFrame(() => resolve(true))));
  const rotated = await signature(s);
  assert.notEqual(rotated, before);
  for (const plan of ['option', 'original']) {
    await page.click('[data-plan="' + plan + '"]');
    await rendered(s, 'pano');
  }
  assert.equal(await signature(s), rotated);
  assert.ok(!s.log.requests.some(u => /\.glb/.test(u)), '360 views work without the full GLB');
});

test('Switching 3D models changes the room geometry and dimensions, and the whole house can be framed', async s => {
  const page = s.page;
  await page.goto(url + '?view=model&room=bath');
  await rendered(s, 'model');
  const after = await signature(s);
  assert.equal(await page.$eval('#span', n => n.innerText), '16½″');
  await s.shot('bath');
  await page.click('[data-plan="original"]');
  await rendered(s, 'model');
  assert.equal(await page.$eval('#span', n => n.innerText), '11¾″');
  assert.notEqual(await signature(s), after);
  await page.click('[data-plan="option"]');
  await rendered(s, 'model');
  assert.equal(await signature(s), after);
  await page.click('#whole');
  assert.equal(await page.$eval('#span', n => n.hidden), true);
  assert.notEqual(await signature(s), after);
  await s.shot('house');
  await page.click('#reset');
  assert.equal(await signature(s), after);
});

test('On a phone the room strip, study link and 3D controls are reachable', { preset: 'phone' }, async s => {
  await s.open();
  await Promise.all([s.page.waitForNavigation(), s.press('#landing .study-link')]);
  await s.page.waitForSelector('[data-room="office"]');
  await s.page.tap('[data-room="office"]');
  await s.press('[data-mode="model"]');
  await rendered(s, 'model');
  assert.equal(await s.page.$eval('#span', n => n.innerText), '30″');
  assert.ok(await s.page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  assert.ok(await s.page.evaluate(() =>
    document.querySelector('.actions').getBoundingClientRect().top >=
    document.querySelector('#view').getBoundingClientRect().bottom), 'controls must leave the whole plan visible');
  const before = await signature(s);
  await s.press('#plus');
  await s.waitFor(() => document.querySelector('#span').offsetHeight > 60);
  assert.notEqual(await signature(s), before);
  await s.press('#whole');
  await s.press('#top');
  await s.shot('phone');
  await s.press('[data-mode="pano"]');
  await rendered(s, 'pano');
  await signature(s);
});

test('The primary bath opens as a separate design with measured plans and matching views', async s => {
  const page = s.page;
  await page.goto(url + '?room=suite');
  await Promise.all([page.waitForNavigation(), page.click('#alternate')]);
  await page.waitForSelector('[data-room="entry"]');
  assert.equal(await page.$eval('.links a[download]', a => a.getAttribute('href')), 'primary/McKinley-primary-bath.pdf');
  for (const id of ['entry','soak','vanity','screen','above','plan']) {
    await page.click('[data-room="' + id + '"]');
    for (const plan of ['original','option']) {
      await page.click('[data-plan="' + plan + '"]');
      assert.deepEqual(await page.$eval('#photo', async n => {
        await n.decode();
        return [n.getAttribute('src'),n.naturalWidth,n.naturalHeight];
      }), ['primary/' + plan + '/' + id + '.webp',2100,['plan','above'].includes(id) ? 2100 : 1400]);
      if (id === 'plan') {
        const annotations = await page.$eval('#annotations svg', n => n.textContent);
        assert.ok(annotations.includes(plan === 'option' ? '45″ aisle' : '57″ aisle'));
        assert.equal(annotations.includes('30″ gap'), plan === 'option');
      }
    }
  }
  await s.shot('primary-plan');
  assert.ok(!s.log.requests.some(u => /\.glb|\/panos\//.test(u)));
});

test('The bath uses the new house in 3D and both 360 camera positions', { preset: 'phone' }, async s => {
  const page = s.page;
  await page.goto(url + '?study=primary&room=entry&view=model');
  await rendered(s, 'model');
  assert.ok(s.log.requests.some(u => u.includes('/primary/primary.glb')));
  const wider = await signature(s);
  assert.equal(await page.$eval('#span', n => n.innerText), '48″');
  await s.press('[data-plan="original"]');
  await rendered(s, 'model');
  assert.equal(await page.$eval('#span', n => n.innerText), '36″');
  assert.notEqual(wider, await signature(s));
  await s.press('[data-mode="pano"]');
  await rendered(s,'pano');
  const cameras = new Set();
  for (const id of ['entry','soak']) {
    await page.tap('[data-room="' + id + '"]');
    for (const plan of ['original','option']) {
      await s.press('[data-plan="' + plan + '"]');
      await rendered(s,'pano');
      cameras.add(await signature(s));
    }
  }
  assert.equal(cameras.size,4);
  for (const id of ['A0','S1']) {
    assert.ok(s.log.requests.some(u => u.includes('/primary/panos/'+id+'.webp')));
    assert.ok(s.log.requests.some(u => u.includes('/original/panos/'+id+'.webp')));
  }
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  await s.shot('primary-phone');
});

test('Floor plan gallery opens from the study and shows every sheet and full frame', async s => {
  const page = s.page;
  await page.goto(url + '?study=primary');
  await Promise.all([page.waitForNavigation(), page.click('a[href="alternatives/"]')]);
  const pictures = new Set();
  for (const key of ['bath','floor','inside','compare','living','entry','refinement']) {
    await page.click('nav a[href="#'+key+'"]');
    await page.waitForSelector('#views[data-group="'+key+'"]');
    const pdf = await page.$eval('a[download]', a=>a.getAttribute('href'));
    assert.equal(pdf, key==='refinement' ? '../proposal/McKinley-proposal.pdf' : 'McKinley-options.pdf');
    const links = await page.$$eval('#views a', as=>as.map(a=>a.hash));
    assert.ok(links.length >= 3);
    for(const hash of links) {
      await page.click('#views a[href="'+hash+'"]');
      await page.waitForSelector('#views a[href="'+hash+'"][aria-current]');
      const result = await page.$eval('#large img', async img=>{
        await img.decode();
        return [img.src, img.naturalWidth, img.closest('a').href, document.querySelector('#size').href];
      });
      assert.equal(result[0], result[2]);
      assert.equal(result[0], result[3]);
      assert.ok(result[1] >= 1600);
      pictures.add(result[0]);
    }
  }
  assert.equal(pictures.size, 28);
  await s.shot('gallery');
});

test('On a phone the gallery can go straight to the second shower and both whole-house plans', {preset:'phone'}, async s => {
  const page = s.page;
  await page.goto(url+'alternatives/#bath/3');
  await page.waitForSelector('#large img[src="views/updated-plan.webp"]');
  for (const hash of ['bath/3','floor','floor/1','floor/2','refinement','refinement/1','refinement/2']) {
    if (hash!=='bath/3') await s.press('a[href="#'+hash+'"]');
    await page.waitForSelector('a[href="#'+hash+'"][aria-current]');
    await page.$eval('#large img',img=>img.decode());
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth));
  }
  await s.shot('gallery-phone');
});

for (const preset of ['desktop','phone']) {
  test('December 9 plan comparison and source sheets on '+preset, preset==='phone'?{preset}:{}, async s=>{
    const page=s.page;
    await page.goto(url+'alternatives/#proposal/old');
    await page.waitForSelector('#revision[data-study=suite] #drawing');
    assert.equal(await page.$eval('a[download]',a=>a.getAttribute('href')),'../floor/McKinley-floor-plan.pdf');
    await s.press('[data-choice="pair"]');
    assert.match(await page.$eval('.old figcaption',el=>el.textContent),/3′ × 5′/);
    assert.match(await page.$eval('.new figcaption',el=>el.textContent),/4′ × 5′/);
    await s.shot('wide-toilet-'+preset);
    await s.press('[data-choice="width"]');
    await page.waitForSelector('#drawing[data-mode="width"] img');
    const pair=await page.$$eval('.sliderbox img',els=>Promise.all(els.map(async im=>{await im.decode();return im.naturalWidth;})));
    assert.deepEqual(pair,[1560,1560]);
    await page.focus('.sliderbox input');
    await page.keyboard.press('ArrowLeft');
    assert.equal(await page.$eval('.sliderbox',b=>b.style.getPropertyValue('--slice')),'49%');
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    await s.shot('width-slider-'+preset);
    await s.press('.tabbar a[href="#proposal/archived-views"]');
    await page.waitForSelector('.suiteViews img');
    const widths=await page.$$eval('.suiteViews img',els=>Promise.all(els.map(async im=>{await im.decode();return im.naturalWidth;})));
    assert.deepEqual(widths,Array(6).fill(1560));
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    await s.shot('suite-views-'+preset);
    for(const [i,id] of ['suite','office','kitchen'].entries()){
      const hash='#proposal/'+(i||'old');
      await s.press('.tabbar a[href="'+hash+'"]');
      await page.waitForSelector('#revision[data-study="'+id+'"]');
      for(const mode of ['pair','old','new','raw','wipe']){
        await s.press('[data-choice="'+mode+'"]');
        await page.waitForSelector('#drawing[data-mode="'+mode+'"]');
        const bounds=await page.$$eval('#drawing svg',els=>els.map(el=>el.getBoundingClientRect().width));
        assert.ok(bounds.length && bounds.every(n=>n>240));
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      }
      await page.focus('.sliderbox input');
      await page.keyboard.press('ArrowRight');
      assert.equal(await page.$eval('.sliderbox',b=>b.style.getPropertyValue('--slice')),'51%');
    }
    await s.press('.tabbar a[href="#proposal/3"]');
    await page.waitForSelector('.references img');
    const imgs=await page.$$eval('.references img',els=>Promise.all(els.map(async im=>{await im.decode();return im.naturalWidth;})));
    assert.deepEqual(imgs,[2790,2790]);
    await s.press('.tabbar a[href="#proposal/4"]');
    await page.waitForSelector('.mapped svg');
    await s.shot('locations-'+preset);
    await s.press('.mapped svg a[href="#proposal/1"]');
    await page.waitForSelector('#revision[data-study="office"]');
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  });
}

for (const preset of ['desktop','phone']) {
  test('Direct primary bath access and whole-house review on '+preset, preset==='phone'?{preset}:{}, async s=>{
    const page=s.page;
    const within=async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    const decode=async selector=>page.$$eval(selector,imgs=>Promise.all(imgs.map(async img=>{await img.decode();return img.naturalWidth;})));
    await page.goto(url+'alternatives/#proposal');
    await page.waitForSelector('#planPair .current svg');
    assert.match(await page.$eval('#planPair .current',el=>el.textContent),/Direct to bath/);
    assert.match(await page.$eval('#planPair .current',el=>el.textContent),/No divider/);
    assert.equal(await page.$eval('a[download]',a=>a.getAttribute('href')),'../five/McKinley-redesign.pdf');
    for(const mode of ['old','new','raw','pair','render']){
      await s.press('[data-view="'+mode+'"]');
      await page.waitForSelector('[data-view="'+mode+'"][aria-pressed=true]');
      await within();
    }
    assert.equal((await decode('#planPair img')).length,2);
    await s.press('.tabbar a[href="#proposal/home"]');
    await page.waitForSelector('.houseMap button');
    assert.equal((await page.$$('.houseMap button')).length,8);
    for(let i=0;i<8;i++){
      await s.press('.houseMap button[data-spot="'+i+'"]');
      await page.waitForSelector('.spotNav [data-spot="'+i+'"][aria-pressed=true]');
      assert.deepEqual(await decode('#place img'),[i===0?1536:1440]);
      await within();
    }
    await s.shot('new-house-'+preset);
    await s.press('[data-view="compare"]');
    assert.equal((await decode('#mapStage img')).length,2);
    for(const [tab,count] of [['5',8],['rooms',12],['value',0],['source',2]]){
      await s.press('.tabbar a[href="#proposal/'+tab+'"]');
      await page.waitForSelector('.tabbar [aria-current][href="#proposal/'+tab+'"]');
      assert.equal((await decode('.next img')).length,count);
      await within();
    }
    await s.press('#back');
    await page.waitForSelector('#revision[data-study=suite]');
    await s.press('#back');
    await page.waitForSelector('#planPair .current svg');
  });
}

for (const preset of ['desktop','phone']) {
  test('Bedroom entry comparison and walk from the hall on '+preset, preset==='phone'?{preset}:{}, async s=>{
    const page=s.page;
    await s.open();
    const link=await page.$eval('#landing .entry-link',a=>a.href);
    assert.equal(new URL(link).searchParams.get('compare'),'entry');
    await Promise.all([page.waitForNavigation(),s.press('#landing .entry-link')]);
    await page.waitForSelector('#bathmodal.open #bathPair[data-view="landing"]');
    assert.match(await page.$eval('#bathPair',p=>p.textContent),/5⅞″ to bath wall/);
    for (const angle of ['landing','hall','plan']) {
      await s.press('[data-angle="'+angle+'"]');
      const files=await page.$$eval('#bathPair img',async images=>{
        await Promise.all(images.map(i=>i.decode()));
        return images.map(i=>new URL(i.src).pathname.split('/').pop());
      });
      assert.deepEqual(files,[(angle==='plan'?'suite':angle)+'-before.webp',angle+'-after.webp']);
      assert.ok(await page.$eval('#bathmodal',m=>m.scrollWidth<=innerWidth));
      if (angle==='landing') {
        const arcs=await page.$$eval('#bathPair svg use[href="#doorArc"]',uses=>uses.map(u=>u.getBoundingClientRect().width));
        assert.ok(arcs.length===2 && arcs.every(w=>w>50));
        await s.shot('entry-swing-'+preset);
      }
    }
    await s.press('#switchPair');
    await page.waitForSelector('#bathPair[data-view="vanity"]');
    await s.press('#bathmodal .modal-close');
    await s.waitRest('P0',20000);
    await s.waitSharp('P0');
    await s.shot('bedroom-to-door-'+preset);
    await s.open('?sweep=H3');
    await s.waitRest('H3',20000);
    for(const id of ['T2','S0','S1','A0']){
      const here=(await s.state()).sweep;
      assert.ok((await s.tour()).sweeps.find(stop=>stop.id===here).links.includes(id));
      await page.evaluate(id=>window.TOUR.goTo(id,{reset:true}),id);
      await s.waitRest(id,20000);
    }
  });

  test('Open bath model, overhead and three panoramas on '+preset, preset==='phone'?{preset}:{}, async s=>{
    const page=s.page;
    const shown=async key=>{
      await page.waitForSelector('#live[data-view="'+key+'"]');
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth && document.querySelector('#poster').hidden));
      assert.equal(await page.$eval('[data-mode][aria-pressed=true]',el=>el.dataset.mode),key);
    };
    await s.open();
    const link=await page.$eval('#landing .bath-link',a=>a.href);
    assert.equal(new URL(link).searchParams.get('sweep'),'A0');
    await Promise.all([page.waitForNavigation(),s.press('#landing .bath-link')]);
    await s.waitFor(() => typeof window.TOUR?.getState === 'function', { what: 'the main tour after navigation' });
    await s.ready();
    await s.waitRest('A0',20000);
    assert.equal((await s.state()).mode,'inside');
    await s.waitSharp('A0');
    await s.shot('main-bath-'+preset);
    await s.press('#compareBath');
    for (const angle of ['vanity','door','plan']) {
      await s.press('[data-angle="'+angle+'"]');
      const pair = await page.$$eval('#bathmodal.open #bathPair img',async images=>{
        await Promise.all(images.map(i=>i.decode()));
        return images.map(i=>[new URL(i.src).pathname.split('/').pop(),i.naturalWidth,i.naturalHeight]);
      });
      assert.deepEqual(pair.map(x=>x[0]),[angle+'-before.webp',angle+'-after.webp']);
      assert.deepEqual(pair[0].slice(1),pair[1].slice(1));
      assert.ok(await page.$eval('#bathmodal',m=>m.scrollWidth<=innerWidth));
    }
    await s.shot('bath-plans-'+preset);
    await Promise.all([page.waitForNavigation(),s.press('#roomBath')]);
    await shown('shower');
    assert.match(await page.$eval('#desc',el=>el.textContent),/no divider between the sinks and the toilet/i);
    for (const key of ['door','center','model']) {
      await s.press('[data-mode="'+key+'"]');
      await shown(key);
    }
    const frame=async()=>Buffer.from(await (await page.$('#live')).screenshot());
    const initial=await frame();
    await s.press('#top');
    const top=await frame();
    assert.ok(!initial.equals(top));
    await page.focus('#live');
    await page.keyboard.press('ArrowDown');
    assert.ok(!top.equals(await frame()));
    await s.press('#reset');
    assert.ok(initial.equals(await frame()));
    await page.goto(url+'openbath/?direct#model');
    await shown('model');
    await s.shot('open-bath-'+preset);
    await s.open('?sweep=A0&compare=bath');
    await page.waitForSelector('#bathmodal.open #roomBath',{visible:true});
    assert.ok((await page.$eval('#roomBath',a=>a.href)).startsWith(url+'openbath/'));
    assert.match(await page.$eval('#bathPair',p=>p.textContent),/21¾″ to toilet center/);
    await s.press('#bathmodal .modal-close');
    await s.waitRest('A0',20000);
    await page.waitForSelector('#compareBath',{visible:true});
    await s.open('?sweep=S0&compare=bath');
    await page.waitForSelector('#bathmodal.open #bathPair[data-view="door"]');
    assert.match(await page.$eval('#bathPair',p=>p.textContent),/3⅝″ to counter/);
  });
}
