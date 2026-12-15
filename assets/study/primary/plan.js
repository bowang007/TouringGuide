// Dimensions follow shoot.py's 9.52-foot orthographic square, centered on the room.
// Distinguish the nominal wall-to-glass footprint from finished face-to-face spans.
export function annotatedPlan(plan) {
  const after = plan === 'option';
  const color = after ? '#174737' : '#87452d';
  const p = (x,z) => [1000*(x-.215)/9.52, 1000*(z-18.8935)/9.52];
  const tag = (x,y,text,w,h=54,fill=color) => `
    <rect x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}" fill="${fill}" fill-opacity=".96" rx="8"/>
    <text x="${x}" y="${y+10}" fill="white" text-anchor="middle" font-size="31" font-weight="600">${text}</text>`;
  function line(x,z,u,v) {
    const [a,b]=p(x,z), [c,d]=p(u,v);
    const ticks = x===u ? `M${a-12} ${b}h24 M${c-12} ${d}h24` : `M${a} ${b-12}v24 M${c} ${d-12}v24`;
    const path = `M${a} ${b}L${c} ${d} ${ticks}`;
    return `<path d="${path}" stroke="#23362a" stroke-width="7"/><path d="${path}" stroke="white" stroke-width="3.6"/>`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" font-family="Arial,sans-serif">
    ${tag(147,381,'58″ tub',157)}
    ${tag(487,289,'Toilet',129)}
    ${tag(829,78,'Entry',137)}
    ${tag(887,651,'77″ vanity',179)}
    ${tag(after?204:159,737,after?'48 × 48″':'36 × 48″',195)}
    ${tag(after?204:159,791,'Shower',151,48)}
    ${line(after?4.241:3.241,27.18,7.975,27.18)}
    ${tag(after?618:562,869,after?'45″ aisle':'57″ aisle',173)}
    ${after?line(4.225,24.378,4.225,26.91)+tag(533,734,'30″ gap',169)
      +'<path d="M558 632Q558 671 507 671H350l19 -15m-19 15 19 15" fill="none" stroke="#174737" stroke-width="10"/><path d="M558 632Q558 671 507 671H350l19 -15m-19 15 19 15" fill="none" stroke="white" stroke-width="5"/>':''}
    ${after?'<path d="M751 15H465l19 -10m-19 10 19 10" stroke="#174737" stroke-width="10" fill="none"/><path d="M751 15H465l19 -10m-19 10 19 10" stroke="white" stroke-width="5" fill="none"/>':''}
    </svg>`;
}
