// Inches from the northwest corner of the original closet. Both comparisons
// have precisely the same viewBox. Dimensions come from home.json and open.json.
(() => {
const {rect:r,path:p,text:t,oval,move,chip,dim,door,glass,outline,sink,wc,svg,wall,cream,quiet,paper,green,tile,blue}=window.McKinleyPlans.pen;
const rust='#a6452a', mint='#d9eee5', sand='#eee2ce', teal='#167163';
const caption=(x,y,a,b,c=wall,size=5.2)=>t(x,y,a,size,c,700)+t(x,y+6.7,b,size-.32,c,600);
const route=(x,from,to,c)=>p('M'+x+' '+from+' V'+(to-3),c,2.4,'4 1.5')+p('M'+(x-4)+' '+(to-5)+'l4 5 4 -5',c,2.2);
const pocket=(x,y,len)=>r(x,y,len,5)+r(x+1,y+2,len-2,1,paper);
const hanging=(length)=>r(0,0,24,length,sand)+Array.from({length:14},(_,i)=>p('M2 '+(2+i*4)+'l20 2',quiet,.45)).join('')+
  p('M12 1v57',wall,.65)+move(12,29,chip(0,0,'Hanging',wall,5),-90);
function suite(after){
  let g=r(0,-29,133,93.32,cream)+r(0,64,114,113,tile)+r(-4,-29,4,210)+
    r(0,177,118,4)+r(114,after?80.3:86,4,after?97:91)+glass(-4,80.5,4,36)+
    r(133,-29,4,22.64)+r(133,25.64,4,after?8.86:60.36)+door(133,25.64,32,90,-1)+
    t(50,-19,'Primary bedroom',6.1)+t(117.5,16,'Hall',5)+p('M143 8H115l4 -3m-4 3l4 3',wall,1.2);
  const w=29;
  g+=outline(2.25,67.85,w,58,paper,w/2)+outline(5,71,w-5.5,51,tile,(w-5.5)/2)+
     move(2.25+w/2,96,t(0,1.7,'58″ tub',5.5),-90);
  {
    g+=r(0,0,59.5,60,'#f5ebda')+hanging(60)+r(24,40,35.5,20,sand)+r(24,40,35.5,.7,quiet)+
       caption(41.5,19,'Walk-in','≈ 5′ × 5′',wall,5.4)+t(41.5,52,'Storage',5.2)+
       pocket(0,-5,30.5)+r(58.5,-5,5.5,5)+r(59.5,0,4.5,64.32)+r(0,60,59.5,4.32)+
       r(64,34.5,50,30,tile)+pocket(96,29.5,41)+r(114,34.5,4.45,45.8)+r(118.45,34.5,18.55,45.8,sand)+
       r(118,80.3,19,4.7)+move(128,57,t(0,1.5,'Hall linen',5.1),-90)+
       r(67,0,26,78,mint,2.5)+route(80,-12,78,green)+
       t(42,-8,'Closet',4.9,quiet)+chip(80,26,'32″',green,5.6,18)+
       chip(60,86,'Direct to bath',green,5.4,47)+
       r(0,129,62,48,'#d6ebee')+p('M0 129H30',blue,1.6)+r(16,150,4,4,paper,.25,blue)+
       caption(36,151,'Walk-in','shower',wall,5.7)+t(36,166,'62 × 48″',5.6,teal);
    const y=after?56:38;
    g+=outline(96,y,18,66,after?mint:cream)+sink(104,y+13)+sink(104,y+51)+t(105,y+34,'66″',5.45);
    if(after){
      g+=p('M96 38H114V55H96Z',rust,.85,'2 1.2')+
        p('M105 41v11m-2.5 -3l2.5 3 2.5 -3',green,1.3)+chip(84,48,'↓ 18″',green,5.3,19)+
        r(62,123,52,54,'#e3f1eb')+wc(114,156,90)+
        t(88,133,'No divider',5.1,green)+
        p('M84 156H66m4 -3l-4 3 4 3',green,1.5)+
        t(74.5,150,'Open',4.9,green)+p('M61 130V176',blue,.8,'2 1.2')+
        dim(121,122.5,121,177,'≈55″',green,5.6,true);
    }else{
      g+=r(62,111.2,4,66,rust)+r(66,111.2,48,6,rust)+r(67.5,111.2,30,6,tile)+r(98,112.6,15,1,paper)+r(98,114.7,15,1,paper)+
       r(66,117.2,48,60,'#fae6dc')+wc(90,177.2,180)+caption(90,129,'Private WC','4′ × 5′',rust,5.8)+
       t(83,107,'30″ door',4.9,rust)+dim(121,117,121,177,'60″',rust,5.6,true);
    }
  }
  return svg('-8 -32 155 218',after?'Open floor between the vanity, toilet and shower. Both sinks moved 18 inches.':'Previous enclosed toilet and 66-inch vanity',g);
}
window.directPlan=suite;
})();
