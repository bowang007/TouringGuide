// Keep old discussion links usable. Only #proposal and its subviews use this review.
window.showFloorReview = function (part) {
  const studies=window.McKinleyPlans.studies;
  const idx=part==='archived-views'?5:['1','2','3','4'].includes(part) ? Number(part) : 0;
  const s=studies[idx], root=document.querySelector('#revision');
  root.dataset.study=s?.id || (idx===5?'views':idx===4?'map':'source');
  const at=i=>'#proposal/'+(i===5?'archived-views':i||'old');
  const sheetURL=n=>'../../../sizes/lastEdition.pdf#page='+n;
  const link=(href,t)=>'<a href="'+href+'" target="_blank" rel="noopener">'+t+' ↗</a>';
  const labels=[...studies.map(t=>t.short),'Original drawings','Whole house','Suite in 3D'];
  const nav=[0,5,1,2,3,4].map(i=>
    '<a href="'+at(i)+'" '+(i===idx?'aria-current="page"':'')+'>'+labels[i]+'</a>').join('');
  document.querySelector('header a[download]').href='../floor/McKinley-floor-plan.pdf';
  document.querySelector('#back').href='#proposal';
  document.querySelector('#back').textContent='Current design →';
  document.title='Floor plan review · 1095 W McKinley';
  root.innerHTML='<div class="route"><div class="tabbar">'+nav+'</div>'+
    '<div class="sourceRef">'+link(sheetURL(6),'Architect’s PDF · A2.1')+'</div></div>';
  if (idx===5){
    root.innerHTML+='<h1>Inside the revised primary suite</h1>'+
      '<p>Walk through the closet to the bath, then turn left for the private toilet room. Select any image to see it full size.</p>'+
      '<div class="suiteViews">'+window.McKinleyPlans.suiteViews.map(([key,title,note])=>{
        const src='../suite/'+key+'.webp';
        return '<figure><a href="'+src+'" target="_blank" rel="noopener"><img alt="'+title+'" src="'+src+'"></a>'+
          '<figcaption><h2>'+title+'</h2><p>'+note+'</p></figcaption></figure>';
      }).join('')+'</div><div class="sourceRef"><a href="#proposal/old">Compare the 3′ and 4′ toilet rooms →</a></div>';
    return;
  }
  if (idx===4){
    root.innerHTML+='<div class="mapped"><div>'+window.McKinleyPlans.map('../floor/A2.1.png')+'</div><article><h1>Where I’d make changes</h1><p>Choose a numbered area on the architect’s remodel plan to compare it with the proposal.</p>'+
    window.McKinleyPlans.picks.map(([title,note],i)=>'<a href="'+at(i)+'"><h2>'+(i+1)+' &nbsp; '+title+' →</h2><p>'+note+'</p></a>').join('')+
    '<div class="sourceRef">'+link(sheetURL(6),'View the original drawing')+'</div></article></div>';
    return;
  }
  if (!s){
    root.innerHTML+='<h1>Original drawings from December 9</h1><p>These are the architect’s drawings. Red dashed lines on A1.1 show demolition. Open either sheet to zoom in on the actual dimensions.</p>'+
    '<div class="references">'+['A1.1','A2.1'].map((id,i)=>
      '<div><h2>'+id+' &nbsp; '+(i?'Architect’s remodel':'Existing house')+'</h2>'+
      '<div class="sourceRef">'+link(sheetURL(i?6:2),'Open sheet '+(i?6:2))+' &nbsp; '+link('../floor/'+id+'.png','Full-size plan')+'</div>'+
      '<a target="_blank" rel="noopener" href="../floor/'+id+'.png"><img alt="'+id+' original floor plan" src="../floor/'+id+'.png"></a></div>').join('')+'</div>';
    return;
  }
  const before=idx===0?'Earlier':'Before',afterLabel=idx===0?'New':'After';
  const modes=[['pair','Side by side'],['old',before],['new',afterLabel],['wipe','Slide'],['raw','A2.1 detail']];
  if(idx===0) modes.splice(4,0,['width','3D slide']);
  root.innerHTML+='<div class="topic"><div><h1>'+s.title+'</h1><p>'+s.subtitle+'</p></div></div>'+
   '<div class="compareTools"><div class="choices" role="group" aria-label="Plan comparison">'+
     modes.map(([id,t])=>'<button type="button" data-choice="'+id+'">'+t+'</button>').join('')+
   '</div><a id="boardLink" target="_blank" rel="noopener" href="../floor/'+s.id+'.png">Full-size comparison ↗</a></div>'+
   '<div class="drawingArea" id="drawing"></div>'+
   '<div class="facts"><div><h3>What you gain</h3><p>'+s.note+'</p></div><div><h3>What you give up</h3><p>'+s.trade+'</p></div><div><h3>Before committing</h3><p>'+s.check+'</p></div></div>'+
   '<div class="basis">Based on HW Architecture · A2.1 · December 9, 2026. The comparisons are scaled design studies. The architect’s drawings and the original 3D tour are unchanged.</div>';
  const area=document.querySelector('#drawing');
  const diagram=(after)=>s.draw(after);
  const [x,y,w,h]=s.crop;
  const raw='<svg viewBox="0 0 '+w+' '+h+'" role="img" aria-label="Detail from page 6, HW Architecture A2.1"><image x="'+(-x)+'" y="'+(-y)+'" width="2790" height="3390" href="../floor/A2.1.png"/></svg>';
  const panel=(after,source=false)=>'<figure class="'+(after?'new':'old')+'"><figcaption><span>'+(source?'Source':after?afterLabel:before)+'</span>'+
       (source?'A2.1 · Original detail':after?s.b:s.a)+'</figcaption><div class="viewport">'+(source?raw:diagram(after))+'</div></figure>';
  const buttons=[...root.querySelectorAll('[data-choice]')];
  function setMode(mode){
    buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.choice===mode)));
    area.dataset.mode=mode;
    document.querySelector('#boardLink').href='../floor/'+(mode==='width'?'width':s.id)+'.png';
    if(mode==='wipe'||mode==='width'){
      const photo=mode==='width';
      const layer=after=>photo?'<img alt="" src="../suite/width'+(after?'48':'36')+'.webp">':diagram(after);
      const caption=photo?'<span>3′ wide</span>Drag to compare<span>4′ wide</span>':'<span>'+before+'</span><span>'+afterLabel+'</span>';
      area.innerHTML='<figure class="wipe"><figcaption>'+caption+'</figcaption>'+
       '<div class="viewport"><div class="sliderbox" style="--slice:50%"><div class="below">'+layer(true)+'</div>'+
       '<div class="above">'+layer(false)+'</div><div class="handle" aria-hidden="true">↔</div>'+
       '<input type="range" min="0" max="100" value="50" aria-label="Move the line to compare '+(photo?'toilet room widths':'floor plans')+'"></div></div></figure>';
      const slider=area.querySelector('input');
      slider.addEventListener('input',()=>slider.parentElement.style.setProperty('--slice',slider.value+'%'));
    } else {
      area.innerHTML=mode==='pair'?panel(false)+panel(true):mode==='raw'?panel(false,true)+panel(true):panel(mode==='new');
    }
  }
  buttons.forEach(b=>b.onclick=()=>setMode(b.dataset.choice));
  setMode(idx===0 && part==='width'?'width':window.innerWidth<720?'new':'pair');
};
