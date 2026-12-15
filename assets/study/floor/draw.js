// Dimensioned studies of HW Architecture A2.1. All plan coordinates are in inches.
// Each pair uses the same origin and zoom. The original sheet is also available as a direct PDF render.
(() => {
const wall='#283d40', paper='#fffef9', quiet='#728486', edge='#8e9d9d', cream='#eee9dc', tile='#edf2f0',
      red='#aa4528', green='#00674f', old='#fbe5d8', fresh='#bde8d5', blue='#47879c';
const rect=(x,y,w,h,c=wall,r=0,stroke='none',sw=.55)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" rx="${r}" stroke="${stroke}" stroke-width="${sw}"/>`;
const path=(p,c=wall,w=.65,dash='',fill='none')=>`<path d="${p}" stroke="${c}" stroke-width="${w}" fill="${fill}" stroke-linejoin="round" stroke-linecap="round" ${dash?'stroke-dasharray="'+dash+'"':''}/>`;
const text=(x,y,s,size=5.2,c=wall,wt=650)=>`<text x="${x}" y="${y}" text-anchor="middle" font-size="${size}" font-weight="${wt}" fill="${c}">${s}</text>`;
const oval=(x,y,a,b,c=paper,stroke=quiet)=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" stroke="${stroke}" stroke-width=".6"/>`;
const move=(x,y,s,deg=0)=>`<g transform="translate(${x} ${y}) rotate(${deg})">${s}</g>`;
function chip(x,y,t,c=green,size=5.6,width=t.length*size*.54+7) {
  return rect(x-width/2,y-size*.94,width,size*1.88,c,1.7)+text(x,y+size*.34,t,size,'white',700);
}
const dash=(p)=>path(p,red,1.1,'3 2');
const dim=(x,y,X,Y,t,c=wall,size=5.6,vert=false)=>{
  const w=t.length*size*.54+4;
  const mark= X===x ? `M${x-2.2} ${y}h4.4 M${x-2.2} ${Y}h4.4` : `M${x} ${y-2.2}v4.4 M${X} ${y-2.2}v4.4`;
  return path(`M${x} ${y}L${X} ${Y} `+mark,c,.85)+move((x+X)/2,(y+Y)/2,
    rect(-w/2,-size*.78,w,size*1.56,paper,1.3)+text(0,size*.34,t,size,c,750),vert?-90:0);
};
const door=(x,y,l,rot=0,flip=1)=>move(x,y,`<g transform="scale(${flip},1)">`+
     path(`M0 ${l} A${l} ${l} 0 0 0 ${l} 0`,quiet,.63)+rect(-.8,0,1.6,l,paper,0,wall,.62)+'</g>',rot);
const glass=(x,y,w,h)=>rect(x,y,w,h,'#dcf2f7',0,blue,.65);
const outline=(x,y,w,h,c=paper,r=.7)=>rect(x,y,w,h,c,r,quiet,.7);
const sink=(x,y)=>outline(x-6.5,y-8.5,13,17,paper,2)+oval(x,y,.82,.82,quiet)+path(`M${x+8} ${y}h-4`,wall,1.35);
const wc=(x,y,deg=0)=>move(x,y,oval(0,15,7.1,12)+oval(0,16,5,8,tile)+outline(-8,0,16,6.8,paper,1.5),deg);
const arrows=(x,y,size=2,c=green)=>path(`M${x-size} ${y-size}L${x} ${y}l${size} -${size}`,c,1.35);
const svg=(vb,title,body)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" role="img" aria-label="${title}" font-family="Arial,sans-serif"><title>${title}</title>${body}</svg>`;
function primary(revised){
  // Identical 58" tub, 72" vanity and 42 x 48" shower in both schemes.
  const c=revised?green:red, fill=revised?fresh:old;
  let s=rect(0,-12,133,76,cream)+rect(0,64,114,113,tile)+rect(114,64,19,22,cream);
  s+=rect(-4,-12,4,193)+rect(-4,177,122,4)+rect(114,86,4,95)+rect(114,86,23,4);
  s+=glass(-4,80.5,4,36)+outline(2.5,67.5,31,58,paper,15.3)+outline(5.6,71,24.8,51,tile,12.4)+
    oval(18,74.5,1,1,quiet)+move(18,97,text(0,1.7,'58″ tub',5.4),-90);
  s+=rect(0,129,42,48,'#d8ecf0')+path('M0 129H42 M42 159V177',blue,1.2)+
    path('M2 131l38 44m0 -44l-38 44',blue,.35)+text(21,151,'Shower',5.2)+text(21,158,'42 × 48″',5.5)+
    path('M42 129v30',blue,.68,'2 1')+path('M40.5 159V177M39 159V177',blue,.7);
  s+=outline(93,105,21,72,cream)+sink(103,119)+sink(103,161)+
    move(103,140,text(0,1.5,'72″',5.1),-90)+dim(42,165,93,165,'51″',wall,5.7)+
    text(67,140,'Double',4.9)+text(67,146.2,'vanity →',4.9);
  s+=text(60,114,'Primary bath',5.8)+text(60,121,'9′6″ × 9′5″',5,quiet);
  s+=text(47,-7,'Bedroom',5,quiet);
  if(!revised){
    s+=rect(0,-4,60,4,wall)+rect(133,-12,4,16)+rect(133,36,4,54)+glass(134.5,-12,1,16);
    s+=outline(0,0,24,60,cream)+path('M12 2v56',quiet);
    for(let n=4;n<=58;n+=4)s+=path('M2 '+n+'l20 1',quiet,.4);
    s+=move(12,30,chip(0,0,'5′ hanging',quiet,5),-90)+outline(24,0,36,12,cream)+text(42,7.7,'Shelves',5);
    s+=text(61,24,'Dressing',5.4)+text(61,31,'passage',5.4);
    s+=path('M143 20H90Q83 20 83 27V32Q83 37 77 37H56Q50 37 50 43V70',c,1.2,'2.7 2')+arrows(50,71,2.5,c);
    s+=text(111,13,'Entry',5.3,c);
    s+=rect(0,60,35,4)+rect(65,60,5,4)+rect(5,61.55,30,.9,paper);
    s+=rect(69,42,64,44,c)+rect(73,46,60,36,fill)+rect(75,82,28,4,tile)+rect(103,83.65,28,.8,paper);
    s+=wc(133,64,90)+text(89,56,'WC',5.8,c)+text(89,65,'3′ × 5′',5.7,c)+text(89,74,'15 sq ft',5,c);
    s+=dim(143,46,143,82,'36″',c,5.5,true)+text(88,95,'Pocket door',4.9,quiet);
  } else {
    s+=rect(133,-12,4,5.64)+rect(133,25.64,4,64.36)+door(133,25.64,32,90,-1);
    s+=text(116,18,'Entry',5.4,c)+path('M143 10h-30l3 -2m-3 2l3 2',c,1);
    s+=rect(0,-4,30,4)+rect(62,-4,11,4)+rect(68,0,5,86,c);
    s+=outline(73,3.4,22.5,24.9,cream)+text(84.2,13.7,'Tall',4.6)+text(84.2,20,'cabinet',4.6);
    s+=rect(0,0,68,59.3,'#edf6f1')+outline(0,0,24,59.3,fresh)+path('M12 2v56',green);
    for(let n=4;n<=57;n+=4)s+=path('M2 '+n+'l20 1',quiet,.4);
    s+=move(12,30,chip(0,0,'Two rails',green,5.2),-90);
    s+=outline(58,10,10,40,cream)+move(63,30,text(0,1.5,'Shelves',4.7),-90);
    s+=text(41,17,'Walk-in',6,green)+text(41,24,'closet',6,green)+dim(24,36,58,36,'34″',green,5.4);
    s+=path('M46 -3V7',green,1.1)+arrows(46,7,2.1)+path('M48 45V70',green,1.1,'2 1.5')+arrows(48,71,2.5);
    s+=rect(0,59.3,34,5)+rect(64,59.3,4,5)+rect(2,61.35,32,1,paper);
    s+=rect(73,28.3,60,58,c)+rect(73,33.3,60,48,fill)+rect(75,81.3,28.5,5,tile)+rect(103.5,83.3,28,1,paper);
    s+=wc(133,57.3,90)+text(89,46,'WC',5.8,c)+text(89,55,'4′ × 5′',5.8,c)+text(89,64,'20 sq ft',5.1,c);
    s+=dim(143,33.3,143,81.3,'48″',c,5.5,true)+text(89,95,'28½″ opening',4.9,green);
    s+=dim(33.5,80,68,80,'34½″',green,5)+text(51,89,'by tub',4.6,quiet);
  }
  return svg('-8 -16 164 202',revised?'Bedroom through walk-in closet into bath with a four by five foot toilet room':'Previous proposal with an open dressing passage and a three by five foot toilet room',s);
}

function front(after){
  // The two bedroom depths and the intervening 70″ bath/closet block always sum to 280″.
  const y=after?102:90, b=y+70, c=after?green:red, fill=after?fresh:old;
  const roomW=178.32;
  let s=rect(0,0,roomW,280,'#f4f0e8')+rect(0,y,roomW,70,fill)+rect(-5,-4,5,284)+rect(0,-4,182.6,4);
  s+=glass(-5,15,5,60)+glass(-5,y+17,5,36);
  s+=rect(138,0,4.3,41)+rect(142.3,36,36,5)+outline(142.3,0,36,36,cream)+text(160,20,'W / D',6);
  s+=rect(roomW,0,4.3,4)+rect(roomW,32,4.3,y-67)+rect(roomW,y-3,4.3,76)+rect(roomW,b+35,4.3,175-b);
  s+=door(roomW,y-3,32,90,-1)+door(roomW,b+3,32,90,1);
  s+=rect(0,y,113,5,c)+rect(169,y,9.32,5,c)+rect(0,y+65,67,5,c)+rect(95,y+65,18,5,c)+rect(169,y+65,9.32,5,c);
  s+=rect(99,y+5,4.32,60,c)+rect(103.32,y+32.5,75,5,c)+path(`M113 ${y+1}h29m-2 2h29 M113 ${b-3}h29m-2 2h29`,c,1.2);
  s+=outline(0,y+5,36,60,'#d9edf0')+text(18,y+38,'Shower',6.4);
  s+=wc(51,y+5)+outline(66,y+5,33,20)+sink(81,y+15)+door(95,y+65,28,180);
  s+=text(60,y+51,'Bath 2',7.2,c)+text(141,y+21,'Closet 2',7.1,c)+text(141,y+54,'Closet 3',7.1,c);
  // Fit the same furniture in both envelopes. The A2.1 office itself shows a desk only.
  s+=outline(39,0,60,18,cream)+text(69,12,'18″ desk',6.9);
  s+=outline(30,y-54,75,54,'#fffdf8',3)+outline(35,y-50,13,46,'#eae2ce',3)+path(`M54 ${y-54}V${y}`,edge,1.5);
  s+=text(79,y-28,'Full bed',7.4)+text(79,y-18,'54 × 75″',6);
  s+=rect(31,18,73,y-72,fill)+dim(68,18,68,y-54,after?'30″':'18″',c,7.7);
  s+=text(121,26,'Office /',7.6)+text(121,36,'Bed 2',7.6);
  s+=chip(124,53,after?'8′6″':'7′6″',c,9.5,36);
  s+=path('M-3 280L52 298H126L181 280',wall,5)+path('M0 280L53 298H125L178 280',blue,2);
  s+=path('M0 280H178',edge,.6,'2 2')+text(89,292,'18″ bay',7,quiet);
  const bed=b+(280-b-60)/2;
  s+=outline(0,bed,80,60,paper,2)+outline(3,bed+3,14,25,cream,2)+outline(3,bed+32,14,25,cream,2)+path('M23 '+bed+'v60',edge,1);
  s+=text(52,bed+33,'Queen',7.2)+text(128,bed+22,'Bedroom 3',7.4)+chip(128,bed+40,after?'9′0″':'10′0″',c,9.5,44);
  s+=dim(36,b,36,bed,after?'24″':'30″',c,6.9)+dim(36,bed+60,36,280,after?'24″':'30″',c,6.9);
  if(after){
    s+=dash('M-4 90H183 M-4 160H183')+path('M195 90V102M195 160V172',green,2)+arrows(195,102,4)+arrows(195,172,4);
    s+=move(196,132,chip(0,0,'+12″',green,8.2),-90);
  } else s+=move(195,125,text(0,0,'Foyer',7,quiet),-90);
  return svg('-19 -10 237 314',after?'Office grows by twelve inches as bath 2 and the closets move toward the bay':'Office and front bedroom on the December 9 plan with a double bed and desk tested in the office',s);
}
function kitchen(after){
  // Local origin at the line of the island seating, x=21.695 ft on the plan.
  const x=after?36:48, c=after?green:red, fill=after?fresh:old;
  let s=rect(-74,-46,284,166,'#f4f0e8')+rect(-78,-3,4,123)+rect(-5,88,4,35)+rect(-5,120,219,4)+rect(210,-46,4,170);
  s+=glass(210,9,4,60)+outline(0,96,210,24,paper)+outline(186,0,24,96,paper);
  s+=outline(0,92,36,28,cream)+text(18,109,'Fridge',6.7);
  s+=outline(91,96,36,24,cream)+text(109,110,'Range',6.7);
  s+=outline(186,24,24,24,cream)+text(198,38.5,'DW',7)+outline(189,50,17,24,cream,2)+oval(197,62,2,2);
  s+=rect(162,24,24,24,'#e2e7e7',0,quiet,.7)+path('M165 27h17v18h-17z',edge,.6,'2 1');
  s+=text(174,38,'Open',6.7,wall);
  s+=rect(x,0,96,48,fill,1,c,1.35)+path(`M${x} 12h96`,c,.8);
  for(let i=0;i<4;i++) s+=oval(x+12+24*i,-1,8.5,8.5,paper,c);
  s+=text(x+48,29,'8′ × 4′ island',8.8,c,740)+text(x+48,40,after?'12″ left':'A2.1',6.2,c);
  s+=dim(x+96,13,186,13,after?'54″':'42″',c,7.6);
  s+=rect(x+96,25,162-x-96,22,fill)+dim(x+96,36,162,36,after?'30″':'18″',c,6.4);
  s+=dim(x+65,48,x+65,96,'48″',wall,7.3);
  s+=path('M-38 107V-20m-5 6l5 -6 5 6',green,1.5,'5 2')+move(-46,35,text(0,0,'To the garden',7,green),-90);
  s+=dim(-74,58,x,58,after?'111″':'123″',quiet,7);
  s+=text(97,-31,'Dining side',7.8,quiet);
  if(after) s+=dash('M144 0V30 M144 42V48')+path('M141 -17H129l4 -3m-4 3l4 3',green,1.7);
  return svg('-87 -52 311 184',after?'Island shifted one foot away from the dishwasher':'Existing island with a 42 inch aisle at the dishwasher',s);
}
const studies=[
 {id:'suite',short:'Primary suite',title:'A wider toilet room and a walk-through closet',draw:primary,
  subtitle:'Move the suite entry toward the bedroom and route the path to the bath through the closet. The toilet room gains a foot.',
  a:'3′ × 5′ toilet room',b:'4′ × 5′ toilet room',
  note:'The room grows from 15 to 20 sq ft. Each side wall is now 24″ from the toilet centerline, up from 18″. About 32″ stays clear in front.',
  trade:'Every trip to the bath crosses the 68″ × 59″ closet. The 34″ aisle works best for one person at a time. The linen recess is gone.',
  check:'The toilet room door opens just 28½″. Have the architect check both pocket doors, ventilation and the new toilet drain location.',
  crop:[399,994,653,921]},
 {id:'office',short:'Front bedrooms',title:'Give the office another foot',draw:front,
  subtitle:'Shift Bath 2 and both closets 12″ toward the bay. Keep the same addition outline and leave the laundry in place.',
  a:'18″ between desk and mattress', b:'30″ between desk and mattress',
  note:'The architect shows a desk. Both drawings here test the same 18″-deep desk and full mattress. The office gains about 15 square feet.',
  trade:'Bedroom 3 goes from 10′ to 9′ deep before the bay. A centered queen mattress has 24″ per side. Bed frames and a chair take more room.',
  check:'Move the shower window and coordinate the bedroom doors, plumbing, front entry trim and vaulted ceiling. Verify actual furniture sizes.',
  crop:[397,1780,922,1348]},
 {id:'kitchen',short:'Kitchen',title:'Move the island 12″ away from the dishwasher',draw:kitchen,
  subtitle:'Keep the 8′ × 4′ island and all four stools. Shift the island left, toward the open hall, while the sink and range stay put.',
  a:'42″ aisle at the dishwasher', b:'54″ aisle at the dishwasher',
  note:'An open dishwasher door projecting 24″ would leave about 18″ to pass today. With the shift, it would leave about 30″.',
  trade:'The hall side loses a foot of open floor, leaving about 111″ to the bath wall. The 48″ aisle facing the range stays the same.',
  check:'Check the selected dishwasher door and handles, fridge swing and power feed. The 24″ projection is a test assumption.',
  crop:[1112,1312,1342,725]}
];
function map(src='A2.1.png') {
  const links=['#proposal/old','#proposal/1','#proposal/2'];
  const zones=[[425,1040,593,775],[425,1830,780,1240],[1490,1390,930,566]];
  return svg('240 95 2440 3200','Architect’s plan with three areas of interest',
      '<image href="'+src+'" width="2790" height="3390"/>'+
      zones.map(([x,y,w,h],i)=>`<a href="${links[i]}" aria-label="${studies[i].short}">
        <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="#00674f" fill-opacity=".10" stroke="#00674f" stroke-width="13"/>
        <circle cx="${x}" cy="${y+65}" r="75" fill="#074e40" stroke="white" stroke-width="10"/>
        ${text(x,y+95,String(i+1),88,'white',700)}</a>`).join(''));
}
const picks=[
  ['Primary suite','Use the entry passage to widen the toilet room to 4′. The walk-in closet becomes the route to the bath. Keep the tub, shower and double vanity.'],
  ['Front bedrooms','Move the bathroom and closets only if the office needs a full bed. For desk use alone, I’d keep the extra foot in Bedroom 3.'],
  ['Kitchen','My first choice. Shift the island 12″ toward the open hall so the dishwasher door leaves more space to pass. All four stools stay.']
];
const suiteViews=[
  ['dressing','Looking through the closet','Two levels of hanging space face 10″ shelves across a 34″ aisle. A 30″ pocket door separates clothes from the bath.'],
  ['room','Inside the 4′ × 5′ toilet room','Centering the same toilet gives you 6″ more on each side. A high shelf keeps the floor clear. The door slides into the wall.'],
  ['entry','From the closet into the bath','The 58″ tub stays under the window. The 42″ × 48″ walk-in shower faces a 72″ double vanity across a 51″ aisle.'],
  ['reverse','Looking back from the shower','The left doorway leads through the closet to the bedroom. The 28½″ opening on the right leads to the toilet, tucked around the corner.'],
  ['plan','The suite from above','The closet sits at the top left and the toilet room at the top right. The wall of the neighboring bathroom stays in place.'],
  ['bedroom','From the bedroom','The suite entry moves about 28½″ toward the bedroom. The tall oak cabinet next to it keeps long clothes out of the closet aisle.']
];
window.McKinleyPlans={studies,map,picks,suiteViews,pen:{rect,path,text,oval,move,chip,dim,door,glass,outline,sink,wc,svg,wall,cream,quiet,paper,green,tile,blue}};
})();
