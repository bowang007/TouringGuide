// Plan coordinates in feet. Both panoramas share their cameras with the December 9 tour.
const frame = [4.975, 23.654, 12.2, 11.9];
const aisle = { original: [3.241, 27.086, 7.975, 27.086], option: [4.241, 27.086, 7.975, 27.086] };
const mouth = { original: [3.225, 25.914, 3.225, 28.247], option: [4.225, 24.378, 4.225, 26.91] };
export const rooms = [
  {
    id: 'entry', label: 'Walk-in', title: 'A wider walk-in shower',
    detail: 'Keep the tub under the skylight and widen the shower by a foot. Two fixed glass panels leave the entrance open toward the vanity. The shower door no longer swings into the aisle.',
    measure: 'Shower footprint', before: '36 × 48″', after: '48 × 48″',
    lineLabels: {original: '36″', option: '48″'},
    note: 'The finished interior measures about 47″ square in the model. Check splash containment, floor depth, drainage and waterproofing before committing to the open entry.',
    stop: 'S1', look: [-148,-16], plan: frame,
    span: {original:[.225,26.3,3.225,26.3], option:[.225,26.3,4.225,26.3]},
  },
  {
    id: 'soak', label: 'Tub', title: 'A bath in natural light',
    detail: 'The freestanding tub stays beneath the frosted window and skylight. A removable oak tray holds a washcloth and bath oils. The filler, drain and window stay in place.',
    measure: 'Tub length', before: '58″', after: '58″',
    note: 'The compact oval keeps the larger shower possible. Try the tub for comfort and check access for cleaning the narrow gaps by the wall and fixed glass.',
    stop: 'A0', look: [-39,-21], plan: frame,
    span: {original:[1.72,19.238,1.72,24.072],option:[1.72,19.238,1.72,24.072]},
  },
  {
    id: 'vanity', label: 'Two sinks', title: 'Space to get ready together',
    detail: 'Keep the 77″ double vanity, two oak mirrors and center drawers. The sink centers stay 41″ apart. A lighter stone floor balances the warm accent wall and cream cabinets.',
    measure: 'Glass to vanity', before: '57″', after: '45″',
    note: 'The shower takes 12″ of floor space. Removing the swinging glass door leaves the aisle available while someone uses the shower. Open drawers still need room.',
    stop: 'A0', look: [101,-15], plan: frame, span: aisle,
  },
  {
    id: 'screen', label: 'Privacy', title: 'A quieter entrance',
    detail: 'Slide the bathroom door into the closet wall to uncover the linen cabinet. A 12″ oak screen carries the switches and hides the tank from the entry. The toilet stays on its original drain.',
    measure: 'Bathroom door', before: 'Hinged', after: 'Pocket',
    note: 'The bowl remains partly visible. A deeper screen would tighten the turn toward the sinks. Check framing, supply lines, switch wiring, shelf support and sound seals for the pocket.',
    stop: 'A0', look: [18,-12], plan: frame,
  },
  {
    id: 'above', label: 'Overhead', title: 'Walk straight into the shower',
    detail: 'Enter at the gap between the long glass panel by the tub and the short glass return by the towels. The rain head and lit niche remain on the far side. A slim drain runs across the entrance.',
    measure: 'Door panel to open gap', before: '28″', after: '30″',
    note: 'The original figure is the width of the hinged leaf. The new gap measures 30.4″. If splash testing calls for it, allow for a glass door without moving the main fixtures.',
    stop: 'S1', look: [-133,-34], plan: frame, span: mouth,
  },
  {
    id: 'plan', label: 'Plan', title: 'All five fixtures in one room',
    detail: 'The tub and shower share the window side. The two sinks face them across an open aisle. The toilet sits beside the entry, behind a short oak screen. The room keeps its 9′6″ × 9′5″ footprint.',
    measure: 'Glass to vanity', before: '57″', after: '45″',
    note: 'This version builds on the earlier suite entrance and shared bath changes. The linen front is about 16″ wide. Keep the original 22″ front if you leave the shared bath wall where it is.',
    stop: 'S1', look: [-147,-25], plan: frame, span: aisle,
  },
];
