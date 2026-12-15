// Each group starts with the printable sheet, followed by full, uncropped views.
const plans = [
  ['Dec 9', 'original-house', 'The original four-bedroom, three-bath plan. The front door is at the bottom and the garden is at the top.'],
  ['Proposed', 'updated-house', 'The proposal uses bath B, widens the shared bath, adds entry storage and keeps the kitchen and garage in place.']
];
const sheets = {
  bath: ['Primary bathroom', [
    ['Overview', 'bath-options.jpg', 'I’d keep the tub by the window. B gives two people more room at the sinks. A is the better choice if you love an open shower. Select a plan to see it up close.'],
    ['Dec 9', '../primary/original/plan.webp', 'The December 9 layout has a 36″ × 48″ shower, a swinging glass door and a 57″ aisle.'],
    ['A · Open', '../primary/option/plan.webp', 'A 48″ square shower has a 30″ open entry and a 45″ aisle. Check where the spray lands.'],
    ['B · Sliding', 'updated-plan', 'The 42″ × 48″ shower gives you a 51″ aisle and keeps the door out of the walkway. The opening is about 28″ with the glass stacked.'],
    ['C · Centered', 'row-plan', 'The earlier layout has a 60″ long shower and a centered tub. Just 11″ separates the tub from the glass. It also changes the plumbing and window.']
  ]],
  floor: ['From entry to garden', [
    ['Overview', 'house-plan.jpg', 'The dotted line follows the path from the front door past the island and dining table. The six numbered changes keep the house footprint intact.'],
    ...plans
  ]],
  inside: ['Inside the bathroom', [
    ['Overview', 'bath-views.jpg', 'Compare the shower glass from the same doorway in A and B. The two lower images show the earlier layout from opposite ends.'],
    ['Dec 9', '../primary/original/entry.webp', 'The original shower door swings out in front of the double vanity.'],
    ['A · Open', '../primary/option/entry.webp', 'Two fixed panels frame the walk-in entrance. The tub stays by the frosted window.'],
    ['B · Sliding', 'updated-entry', 'The telescoping panels are closed here. Allow for a low track and check the actual opening with the glass supplier.'],
    ['C · Tub', 'row-row', 'From the entrance you see the tub directly ahead, with the toilet to the right and the shower to the left.'],
    ['C · Sinks', 'row-row_sinks', 'Looking back from the tub, the double vanity runs along the entrance wall.']
  ]],
  compare: ['Whole house', [
    ['Overview', 'house-comparison.jpg', 'Compare the same rooms side by side. Bedroom 4 is shown as a home office with a daybed for occasional guests. Switch plans to see each one at full size.'],
    ...plans
  ]],
  living: ['Living and dining', [
    ['Overview', 'living-views.jpg', 'Try six chairs around the 7′ table first. Consider the slider separately after checking the framing, threshold and landing.'],
    ['Door · Dec 9', 'original-garden', 'The hinged rear door opens into the living room. Two fixed windows look into the yard.'],
    ['Door · New', 'updated-garden', 'Combine the door and the first window. The slider gives about 44″ of clear opening onto a wider landing.'],
    ['Dining · Dec 9', 'original-kitchen', 'Eight chairs leave a 35″ passage to the garden at the end of the table.'],
    ['Dining · New', 'updated-kitchen', 'Six chairs leave 44″ beside the table. Bring back the two end chairs for gatherings.']
  ]],
  entry: ['Entry and laundry', [
    ['Overview', 'foyer-views.jpg', 'The new bench and tall cabinet fit between bedroom doors. Reversing the laundry door lets it fold back clear of the garage entry.'],
    ['Hall · Dec 9', 'original-foyer', 'The original console and mirror inside the front door.'],
    ['Hall · New', 'updated-foyer', 'The 44″ seat, shoe drawers, pegs and 20″ cabinet leave about 50″ of passage.'],
    ['Doors · Dec 9', 'original-laundry', 'Both doors are shown at 90°. There’s little room to pass between them.'],
    ['Doors · New', 'updated-laundry', 'With the garage door still at 90°, the laundry door parks at 170° against the wall. Check the handle, stops and appliance access.']
  ]],
  refinement: ['Earlier proposal', [
    ['Primary bath', '../proposal/bath.jpg', 'Keep the sliding shower and the tub by the window. A 66″ double vanity lets the oak and frosted glass screen extend 24″ into the room, shielding the toilet as you walk in.'],
    ['House', '../proposal/house.jpg', 'Replace the hall shelf with six drawers and a tall cabinet. This gives you a place for towels near the shared bath and tableware near the dining room.'],
    ['Before and after', '../proposal/comparison.jpg', 'These views compare option B with the two refinements. The screen also hides part of the tub, and the cabinet takes about 5″ more depth than the shelf.']
  ]]
};
const get = selector => document.querySelector(selector);
function show() {
  const [requested,view,focus] = location.hash.slice(1).split('/');
  const review = requested==='proposal';
  document.body.classList.toggle('review',review);
  get('main').hidden=get('nav').hidden=review;
  get('#revision').hidden=!review;
  if (review) {
    if(window.NextHome.nav.some(([k])=>k===(view||''))) window.NextHome.show(view||'',focus);
    else window.showFloorReview(view);
    return;
  }
  get('#back').href='../';
  get('#back').textContent='← Layout study';
  document.title='Floor plan options · 1095 W McKinley';
  const key = Object.hasOwn(sheets, requested) ? requested : 'bath';
  const [heading,items] = sheets[key];
  const index = Object.hasOwn(items,view) && /^\d+$/.test(view) ? Number(view) : 0;
  const [label,name,text] = items[index];
  const src = name.includes('.') ? name : 'views/'+name+'.webp';
  for (const a of document.querySelectorAll('nav a')) {
    if (a.hash === '#'+key) a.setAttribute('aria-current','page');
    else a.removeAttribute('aria-current');
  }
  const views=get('#views');
  if (views.dataset.group !== key) {
    views.dataset.group=key;
    views.replaceChildren(...items.map(([title],i)=>{
      const a = document.createElement('a');
      a.href='#'+key+(i ? '/'+i : '');
      a.textContent=title;
      return a;
    }));
  }
  [...views.children].forEach((a,i)=>{
    if (index===i) a.setAttribute('aria-current','true');
    else a.removeAttribute('aria-current');
  });
  const proposal = key==='refinement';
  get('#counter').textContent=proposal ? 'Proposal 0'+(index+1)+' / 03' : 'Sheet 0'+(Object.keys(sheets).indexOf(key)+1)+' / 06';
  get('a[download]').href=proposal ? '../proposal/McKinley-proposal.pdf' : 'McKinley-options.pdf';
  get('#heading').textContent=heading;
  get('#caption').textContent=text;
  get('#large').href=get('#size').href=src;
  get('#large img').alt=heading+' · '+label+'. '+text;
  get('#large img').src=src;
}
window.addEventListener('hashchange',show);
show();
