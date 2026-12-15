// Orbit center and framed width/height in plan feet. Yaw and pitch are degrees
// at existing tour stops so a plan change keeps the same point of view.
export const rooms = [
  {
    id: 'dining', label: 'Dining', title: 'A clear path to the garden',
    detail: 'Keep the seven-foot table separate from the island. Three chairs on each long side leave both ends open. The tree moves to the far wall, freeing the turn toward the yard.',
    measure: 'Passage beside the table', before: '35″', after: '44″',
    note: 'Measured from the wall to the tucked chair back or the bare table edge. The rear door stays the same width. Bring the end chairs back for a party of eight.',
    span: { original: [22.528, 14.142, 25.415, 14.142], option: [22.528, 14.142, 26.195, 14.142] },
    stop: 'D0', look: [19, -10], plan: [29.6, 13, 19, 22],
  },
  {
    id: 'living', label: 'Living', title: 'More room at the sofa',
    detail: 'Move the round coffee table eight inches toward the television. The sofa stays on the long wall, with the chair turned toward it and the view across the garden intact.',
    measure: 'Seat cushion to table', before: '9″', after: '17″',
    note: 'Try this first with the furniture you already have. Sit down, stand up and check that a drink is still easy to reach.',
    span: { original: [34.990, 6.983, 35.749, 6.983], option: [34.323, 6.983, 35.749, 6.983] },
    stop: 'LA', look: [78, -12], plan: [30.85, 6.7, 18.7, 14],
  },
  {
    id: 'bath', label: 'Shared bath', title: 'Space on both sides',
    detail: 'Move the entrance wall six inches toward the hall. Shift the vanity with it and center the toilet between the vanity and the fixed glass. Keep the shower and add a drain at its entrance.',
    measure: 'Toilet center to shower glass', before: '11¾″', after: '16½″',
    note: 'The vanity side also has 16½″. The hall narrows from 68″ to 62″ and the adjoining linen cabinet from 22″ to 16″. Confirm plumbing, slope and waterproofing with the architect.',
    span: { original: [11.65, 24.384, 11.65, 25.365], option: [11.65, 23.9885, 11.65, 25.365] },
    stop: 'A1', look: [-116, -48], plan: [12.6, 24.0, 8.7, 11.1],
  },
  {
    id: 'suite', label: 'Suite entry', title: 'An open route to the bath',
    detail: 'Replace the swinging suite door with an oak pocket door that slides toward the rear bedroom. Move the switch to the other jamb. The closet still opens from the bedroom.',
    measure: 'Approach to the bath', before: '21½″', after: '29¼″',
    note: 'Measured from the bath jamb to the open suite door or opposite jamb. The bath door still takes up part of the opening. Check the pocket frame, wiring and acoustic privacy.',
    span: { original: [6.886, 18.00, 8.669, 18.00], option: [6.886, 18.00, 9.326, 18.00] },
    stop: 'S0', look: [154, -18], plan: [9.52, 17.1, 11.6, 10],
  },
  {
    id: 'office', label: 'Office', title: 'Office by day, guest room by night',
    detail: 'Replace the central desk with a 60 × 20″ wall desk. A single daybed in a 78 × 40″ oak frame fits opposite, with drawers for bedding and space to reach the closet.',
    measure: 'Desk to daybed', before: 'No bed', after: '30″',
    note: 'The tucked chair leaves about 26″. Move it aside for guests. This layout assumes three everyday bedrooms and occasional overnight use here.',
    span: { option: [4.0, 30.389, 4.0, 32.889] },
    stop: 'B4', look: [-80, -12], plan: [7.65, 32.58, 16.7, 10.8],
  },
  {
    id: 'bay', label: 'Front bay', title: 'Privacy with a view of the trees',
    detail: 'Keep the full-width oak seat and vaulted ceiling. Three bottom-up shades screen the lower glass. A sage cushion makes the center a reading spot and leaves the oak ends free for a book or a cup.',
    measure: 'Lower glass screened', before: 'None', after: '≈27″',
    note: 'Adjust the shade height from the sidewalk sightline. Check the side casements with the selected shade hardware before ordering.',
    stop: 'B3', look: [-159, -8], plan: [7.66, 48.8, 16.6, 12.8],
  },
];
