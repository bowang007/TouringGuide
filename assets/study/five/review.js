(() => {
const plan=window.directPlan;
const root='../five/';
const changed=new Set(['property','suite','open','across','angle','bath','seated','basins','reverse','shower','path']);
const asset=key=>changed.has(key)?'../openbath/'+key+'.webp':root+key.replace('previous-','')+'.webp';
const pdf='McKinley-redesign.pdf';
const nav=[['','Primary suite'],['home','Whole house'],['5','Bath in 3D'],['rooms','Room tour'],['value','Five-year plan'],['source','Original plans']];
const href=k=>'#proposal'+(k?'/'+k:'');
const targets=[
  [105,443,'Open primary bath','Keep both bedroom doors. Turn the toilet toward the shower, remove the divider and move the double vanity 18″ down the wall.','5','angle'],
  [181,457,'Shared bath and linens','Move the bath wall 6″ into the wide hall. The gap between the vanity and shower grows from 27″ to 33″ for the toilet.','rooms','family'],
  [380,487,'Kitchen and pantry','Shift the 8′ island 12″ toward the hall. Allow 54″ beside the dishwasher and 48″ at the range. Store dry goods in the hall tower.','rooms','hub'],
  [330,316,'Living and dining','Use six dining chairs daily. Removing the end chairs opens a straight path from the hall to the garden past the table.','rooms','dining'],
  [332,107,'Garden dining','Keep a clear strip beside the outdoor table. Price the 16′ × 12′ patio and wider sliding door separately before committing.','rooms','terrace'],
  [108,596,'Office or guest room','Keep the closet and fit a 60″ desk opposite a twin daybed. The 30″ gap narrows to about 26″ with the chair tucked in.','rooms','office'],
  [123,760,'Front guest suite','Preserve the full 10′ room depth, private bath and bay seat. Lower shades give privacy from the street.','rooms','bay'],
  [244,664,'Arrival and laundry','Add a shoe bench and tall cabinet. Reverse the laundry swing so the door can park along the wall by the garage entry.','rooms','foyer']
];
const images={
 path:['Two doors from the bedroom','The bathroom is straight ahead, beside the open suite door. The closet has its own entrance on the right.'],
 bath:['Open view from the entry','The vanity ends at the cabinet. There is a clear view of the toilet and shower as you enter.'],
 basins:['Both sinks move 18″','Keep the 66″ × 18″ double vanity. The near end of the counter now starts about 21½″ inside the bath, leaving more space as you enter.'],
 across:['From the shower toward the toilet','The toilet now faces the shower. The toilet centerline sits about 34″ from the end of the vanity and 21″ from the far wall.'],
 angle:['Open on both sides','The toilet sits in the open corner between the 66″ double vanity and the 62″ × 48″ shower.'],
 seated:['Facing the shower','This is the view from the toilet. The only glass panel is on the tub side. The bowl is about 24″ from the shower tile.'],
 shower:['Looking back toward the bedroom','From the shower, you can see along the full length of the vanity to the bedroom door.'],
 'previous-bath':['Earlier · Enclosed','The 4′ × 5′ toilet room had two sliding doors and a full-height partition beside the shower.'],
 closet:['A separate walk-in closet','Keep two hanging levels and a shorter rail for long clothes. The new cabinet in the hall takes folded linens.'],
 reverse:['The route back to bed','The door at the end of the vanity leads straight to the bedroom. The closet stays behind a solid partition.'],
 foyer:['An entry that handles shoes and bags','A 44″ bench, two shoe drawers and a tall cabinet leave about 50″ between the cabinet pull and the opposite artwork.'],
 laundry:['Separate the two door swings','Park the laundry door against the wall on the left. The garage door on the right is shown open 90°. Check appliance and handle clearances.'],
 hall:['Use the wide hall for storage','Put towels in the new linen cabinet beside the bath. Use the opposite 72″ run for dry goods, serving pieces and small appliances.'],
 family:['More room in the shared bath','Move the entry wall and vanity 6″ into the hall, keeping the shower in place. About 46″ remains at the new hall counter.'],
 front:['Front wing from above','The laundry stays in the hall. The two closets and private bathroom separate the office from the bay-window bedroom. Keep the garage available for parking.'],
 office:['Protect the fourth sleeping space','Use a removable daybed with drawers and a shallow desk. The 7′6″ room works best for a single sleeper. Keep the built-in closet.'],
 bay:['Keep the front suite intact','Retain its own bathroom and the full-size bay. Use removable oak-seat cushions and lower shades for street privacy.'],
 kitchen:['A clearer route across the house','Move the four stools and pendants with the island. The window sink, range and refrigerator stay put.'],
 hub:['Room to pass an open dishwasher','The aisle grows from 42″ to 54″. A door projecting 24″ leaves about 30″ to pass. Confirm this with the selected appliance.'],
 dining:['Six everyday seats','Keep the full table and store two end chairs elsewhere. The walk to the garden runs along the television wall.'],
 out:['See the yard from the living room','The study combines one rear door and one window into a wider slider. Confirm the header, sill, steps and landing first.'],
 terrace:['An outdoor dining room','Six seats fit on a 16′ × 12′ paved area. The left side stays open as a route from the slider to the lawn.']
};
const bathKeys=['angle','across','bath','seated','basins','shower','path','closet'];
const houseKeys=['foyer','laundry','hall','family','front','office','bay','kitchen','hub','dining','out','terrace'];
const value=[
 ['01','Decide while the walls are on paper','Reserve the four planned sleeping spaces, three bathrooms, garage and bedroom-to-bath route. Keep the rear bedroom and both front room depths. Tape out the suite, including a person standing at each basin.'],
 ['02','Build for everyday use','Prioritize the island shift, laundry swing, concealed storage and the separate closet. Check door handles, drawer extensions and furniture together. Pick replaceable fittings and a consistent oak, warm white and porcelain palette.'],
 ['03','Price the expensive choices separately','Request separate prices for the bathroom plumbing and glass, shared bath wall, wider rear opening and patio. If the slider requires costly reframing, keep the existing door and window and furnish the yard first.'],
 ['04','Keep the next five years flexible','Use movable office furniture and simple window coverings. Save drawings, approvals, product details, receipts and photos of concealed work. Track repairs as you live here.'],
 ['05','Review before listing','Six to twelve months before sale, review recent comparable Sunnyvale sales with a local agent. Decide how to stage the office and address visible wear, lighting and landscaping then. Avoid a full cosmetic redo based on today’s trends.']
];
const market='These are design priorities for living here and selling in about five years. National buyer surveys can guide choices. They cannot predict a Sunnyvale sale price or how much a specific project will return.';
const research=[
 ['NAHB · 2024 buyer preferences','https://www.nahb.org/news-and-economics/press-releases/2024/02/top-design-trends-for-2024','Laundry, patio space and pantry storage feature in national buyer preferences. This plan uses a laundry closet and pantry cabinet.'],
 ['NAR and NARI · 2025 Remodeling Impact Report','https://www.nar.realtor/press-releases/top-remodeling-projects-for-homeowner-satisfaction-and-cost-recovery-revealed-in-nar-report','Owner satisfaction and estimated cost recovery differ. Set a budget for the features you will enjoy personally.']
];
const title=(h,p)=>'<div class="headline"><h1>'+h+'</h1><p>'+p+'</p></div>';
const link=(src,label)=>'<a class="newLink" target="_blank" rel="noopener" href="'+src+'">'+label+' ↗</a>';
const img=(k,alt)=>'<img src="'+asset(k)+'" alt="'+alt+'">';
const figure=k=>'<figure id="room-'+k+'"><a target="_blank" rel="noopener" href="'+asset(k)+'">'+img(k,images[k][0])+'</a><figcaption><h2>'+images[k][0]+'</h2><p>'+images[k][1]+'</p></figcaption></figure>';
const pair=(keys)=>'<div class="lookbook">'+keys.map(figure).join('')+'</div>';
const map=()=>'<div class="houseMap">'+img('property','Redesigned house, garden at the top and street at the bottom')+targets.map(([x,y,t],i)=>
  '<button data-spot="'+i+'" style="left:'+x/5.4+'%;top:'+y/8.64+'%" aria-label="'+(i+1)+' · '+t+'">'+(i+1)+'</button>').join('')+'</div>';
const item=([x,y,heading,desc],i)=>'<div class="point"><span>'+(i+1)+'</span><div><h2>'+heading+'</h2><p>'+desc+'</p></div></div>';
const notes=[
 ['Toilet faces the shower','Remove the full-height divider and sliding doors. The bowl sits about 24″ from the edge of the shower tile, with no barrier in between.'],
 ['Both sinks move 18″','The 66″ double vanity stays on the same wall. Moving it toward the toilet leaves about 21½″ between the doorway and the start of the counter.'],
 ['No divider by the sinks','The vanity ends about 55″ from the far wall. The toilet is visible from the sinks and doorway. The paper holder moves to the far wall.']
];
const facts=()=>'<div class="brief">'+notes.map(([h,p])=>'<div><h3>'+h+'</h3><p>'+p+'</p></div>').join('')+'</div>';
const confirm='The toilet is open to the shower. The proposed floor drain is illustrative. Have the architect check splash, floor slopes, waterproofing, ventilation and the relocated plumbing before construction.';
const mark=(label,html,fresh)=>'<figure class="frame '+(fresh?'current':'previous')+'"><figcaption>'+label+'</figcaption><div>'+html+'</div></figure>';
const plans=mode=>{
 const a=mark('Earlier · Enclosed toilet',plan(false),false),b=mark('New · Toilet facing shower',plan(true),true);
 if(mode==='render')return mark('Earlier · Enclosed toilet',img('previous-suite','Previous 4 by 5 foot compartment'),false)+mark('New · Open shower side',img('suite','Open toilet area and moved double vanity'),true);
 if(mode==='raw')return mark('Source · A2.1, page 6','<svg viewBox="399 994 653 921" role="img" aria-label="Original primary suite"><image width="2790" height="3390" href="../floor/A2.1.png"/></svg>',false)+b;
 return mode==='new'?b:mode==='old'?a:a+b;
};
const tabs=(modes,active)=>'<div class="nextTabs">'+modes.map(([k,h])=>'<button data-view="'+k+'" aria-pressed="'+(active===k)+'">'+h+'</button>').join('')+'</div>';
const evidence=()=>research.map(([label,u,p])=>'<p>'+link(u,label)+' &nbsp; '+p+'</p>').join('');
const guide=()=>value.map(([num,h,txt])=>'<section><strong>'+num+'</strong><div><h2>'+h+'</h2><p>'+txt+'</p></div></section>').join('');
function show(key,focus){
  const box=document.querySelector('#revision');
  box.dataset.study='next';
  document.title='McKinley · '+nav.find(a=>a[0]===key)[1];
  document.querySelector('header a[download]').href=root+pdf;
  const back=document.querySelector('#back');
  back.href='#proposal/old';back.textContent='Earlier studies';
  box.innerHTML='<div class="route"><div class="tabbar">'+nav.map(([id,h])=>'<a href="'+href(id)+'" '+(key===id?'aria-current="page"':'')+'>'+h+'</a>').join('')+'</div>'+link(root+pdf,'Design review')+'</div><div class="next"></div>';
  const body=box.querySelector('.next');
  window.scrollTo(0,0);
  if(!key){
    const initial=innerWidth<720?'new':'pair';
    body.innerHTML=title('An open corner beside the vanity','There is no divider between the sinks and the toilet. The toilet faces the open shower. The bath and closet still have separate bedroom doors.')+
      '<div class="ribbon">'+tabs([['pair','Compare plans'],['new','New plan'],['old','Earlier'],['render','3D plans'],['raw','A2.1 detail']],initial)+
      '<a class="newLink" href="#proposal/5">Open 3D model and 360° views →</a></div><div id="planPair" class="planPair">'+plans(initial)+'</div>'+facts()+
      '<div class="bridges"><a href="#proposal/5">Tour the bathroom →</a><a href="#proposal/home">See the whole house →</a>'+link(root+'suite.png','Full-size plans')+'</div>'+
      pair(['previous-bath','bath'])+pair(['angle','across'])+'<p class="fine">'+confirm+'</p>';
    body.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>{
      body.querySelectorAll('[data-view]').forEach(el=>el.setAttribute('aria-pressed',String(el===b)));
      body.querySelector('#planPair').innerHTML=plans(b.dataset.view);
    });
  } else if(key==='home'){
    body.innerHTML=title('One house, eight changes','The street is at the bottom. Select a number to see the proposed change, or compare the original and revised models at the same scale.')+
      '<div class="ribbon">'+tabs([['map','Explore changes'],['compare','Compare houses'],['clean','New model']], 'map')+link(root+'house.png','Annotated plan')+'</div><div id="mapStage"></div>';
    const stage=body.querySelector('#mapStage');
    const select=i=>{
      const [x,y,h,desc,section,k]=targets[i];
      stage.querySelectorAll('[data-spot]').forEach(el=>el.setAttribute('aria-pressed',String(+el.dataset.spot===i)));
      stage.querySelector('#place').innerHTML=item(targets[i],i)+'<a class="placePhoto" href="'+asset(k)+'" target="_blank" rel="noopener">'+img(k,h)+'</a><a class="newLink" href="'+href(section)+'/'+k+'">Explore this room →</a>';
    };
    const draw=mode=>{
      body.querySelectorAll('[data-view]').forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.view===mode)));
      if(mode==='map'){
        stage.innerHTML='<div class="walk">'+map()+'<div class="spotInfo"><div id="place" aria-live="polite"></div><div class="spotNav">'+targets.map(([x,y,h],i)=>'<button data-spot="'+i+'">'+(i+1)+' &nbsp; '+h+'</button>').join('')+'</div></div></div>';
        stage.querySelectorAll('[data-spot]').forEach(b=>b.onclick=()=>select(+b.dataset.spot));
        select(0);
      } else {
        const view=(k,h,f)=>mark(h,'<a target="_blank" rel="noopener" href="'+asset(k)+'">'+img(k,h)+'</a>',f);
        stage.innerHTML='<div class="planPair whole">'+(mode==='compare'?view('original','Architect’s remodel',false):'')+view('property','Proposed, including optional patio',true)+'</div>';
      }
    };
    body.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>draw(b.dataset.view));draw('map');
  } else if(key==='5'||key==='rooms'){
    const bath=key==='5', keys=bath?bathKeys:houseKeys;
    body.innerHTML=(bath?title('Inside the new primary bath','Drag to look around. Use the three viewpoints or switch to the 3D model to rotate the entire suite.'):title('From the front door to the garden','The front wing can host guests or a home office. Storage lines the hall, leaving the kitchen and garden connected.'))+
      (bath?'<iframe class="openBath" title="Interactive open bathroom" allowfullscreen src="../openbath/?v=9"></iframe><div class="bridges"><a href="../openbath/?v=9" target="_blank" rel="noopener">Open larger viewer ↗</a><a href="../openbath/suite.glb" download>Download 3D model ↓</a><a href="#proposal">Compare plans →</a></div>':'')+
      pair(keys)+(bath?'<p class="fine">'+confirm+'</p>':'')+'<div class="bridges"><a href="#proposal/home">Return to the floor plan →</a><a href="#proposal/value">What to prioritize →</a></div>';
    if(keys.includes(focus)){
      const selected=document.getElementById('room-'+focus);
      selected.classList.add('selectedRoom');
      selected.parentElement.prepend(selected);
    }
  } else if(key==='value'){
    body.innerHTML=title('What I would do before selling',market)+'<div class="steps">'+guide()+'</div><div class="evidence"><h2>Why prioritize storage and flexibility?</h2>'+evidence()+'</div>';
  } else {
    body.innerHTML=title('Start with the architect’s drawings','HW Architecture · December 9, 2026. A2.1 is the baseline for the redesign. The original plans and walkthrough remain available.')+
      '<div class="references">'+['A1.1','A2.1'].map((id,i)=>'<div><h2>'+id+' · '+(i?'Architect’s remodel':'Existing house')+'</h2>'+link('../../../sizes/lastEdition.pdf#page='+(i?6:2),'Open the PDF')+'<a href="../floor/'+id+'.png" target="_blank" rel="noopener"><img src="../floor/'+id+'.png" alt="'+id+' plan"></a></div>').join('')+'</div>';
  }
  body.insertAdjacentHTML('beforeend','<div class="fine">Based on HW Architecture A2.1 · December 9, 2026 &nbsp; / &nbsp; Concept study for review with the architect &nbsp; / &nbsp; <a href="#proposal/old">Earlier options</a></div>');
}
window.NextHome={show,nav,asset,pdf,plans,notes,facts,mark,figure,images,map,targets,item,market,guide,evidence,confirm};
})();
