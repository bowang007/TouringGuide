"""Write the suite schedule and the 2D section of the same model used for the tour.

These are the finished dimensions of the design option, based on the December 9 set.
Existing scene object indices are retained for Blender's classification and web bake.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'web'))
import sitedata

def apply(scene, data, design, classification):
    rooms = {r['id']:r for r in data['rooms']}
    doors = {d['id']:d for d in data['doors']}

    def room(tag, key, bounds, note):
        r = rooms[tag]
        l, h, t, b = bounds
        r.update(bounds_ft=bounds, width_ft=round(h-l, 3), depth_ft=round(b-t, 3),
                 area_sqft=round((h-l)*(b-t), 2), note=note)
        classification['meta']['rooms'][key].update(bounds_ft_x0x1z0z1=bounds,
            source='audit '+tag+' in the open primary suite')

    room('M01','primary',[.225,11.308,.225,13.168],
         'Primary bedroom with a king bed between the two west windows, W14 and W15. '
         'The rear slider W01 leads to the garden. D18 slides into the wall to the left of the '
         'open connection D10. Continue through D10 to reach the bathroom directly.')
    room('M05','primary_dressing',[.225,5.183,13.585,18.585],
         'Walk-in closet with a 28″ pocket door D18 from the primary bedroom. Hanging space on the '
         'west and south walls, with shelves beside the hanging rail. The bathroom door slides into '
         'the back wall of the closet. Each room has its own entrance from the bedroom.')
    room('M14','entry_nook',[5.558,11.308,13.168,18.585],
         'The vestibule opens to the bedroom through D10. The 32″ hinged door D09 leads to the hall. '
         'A separate 32″ pocket door D08 leads directly into the bathroom. The vestibule measures '
         '5′9″ across at the bedroom and narrows to 50″ beside the hall linen cabinet.')
    # The 50 inch wide approach now belongs to the dry side of the door.
    nook = rooms['M14']
    nook['area_sqft'] = round(5.75*(16.043-13.168) + (9.725-5.558)*(18.585-16.043), 2)
    room('M03','ensuite',[.225,9.725,18.945,28.362],
         'Open primary bathroom, 9′6″ × 9′5″. The 32″ pocket door D08 lines up with the back of the closet. '
         'The 66″ double vanity starts 3⅝″ past the entry wall. Its finished end is 21¾″ from the toilet center. '
         'The toilet faces the 62″ × 48″ walk-in shower, with open floor on both sides. The 58″ tub '
         'sits under W13. The skylight W20 (1′10″ × 2′6″) is in the ceiling over the tub. Glass protects the tub side only. White walls meet a green accent above the toilet. The linen cabinet opens into the hall.')
    r = rooms['M03']
    r.pop('entry_bounds_ft', None)
    r['shower']=dict(bounds_ft=[.225,5.392,24.362,28.362], glass=[.32,2.725],
                     drain=[1.725,26.362], drain_side=.42, opening=[2.725,5.392])
    r['fixtures']=dict(tub=[.413,2.829,19.238,24.072],vanity=[8.225,9.725,19.252,24.762],
                       vanity_end_z=24.803,
                       toilet=[7.40,9.725,25.999,27.225])
    for d in scene['audit']:
        if d['id'] in ('M01','M05','M14','M03'):
            d.pop('entry_bounds_ft', None)
            d.update(rooms[d['id']])
    for r in data['spaces']:
        if r.get('key')=='linen':
            r.update(bounds_ft=[10.096,11.65,16.46,20.778], width_ft=1.554, depth_ft=4.318,
                     area_sqft=6.71, note='Built-in linen cabinet beside the primary bathroom, with three fronts opening into the hall.')
        if r.get('key')=='hall':
            r['note']='The hall links the two bedroom wings and the living area. The linen cabinet faces the hall just south of the primary suite entry D09.'

    def slider(tag,c,lo,hi,leaf,direction):
        d=doors[tag]
        for k in ('hinge','swing','deg'):
            d.pop(k,None)
        d.update(c=c,start=lo,end=hi,width=round(hi-lo,3),leaf='pocket',staged=leaf,
                 type='Pocket door from the bedroom side. The leaf slides '+direction+' into the wall.')
    slider('D08',18.765,5.558,8.225,[2.833,5.547,18.705,18.825],'west')
    slider('D18',13.377,2.767,5.100,[.374,2.755,13.317,13.437],'west')
    doors['D09'].update(start=13.055,end=15.722,staged=[8.669,11.256,15.56,15.675])
    doors['D10'].update(start=5.558,end=11.308,width=5.75,c=13.168,
                        type='Open connection from the bedroom to the vestibule, full height and without a door.')

    def piece(index,x0,x1,z0,z1,y0=0.,y1=8.):
        ob=scene['objects'][index]
        ob.update(p=[round((a+b)/2,5) for a,b in [(x0,x1),(y0,y1),(z0,z1)]],
                  s=[round(b-a,5) for a,b in [(x0,x1),(y0,y1),(z0,z1)]],rot=0)
    # Existing plan symbols. The pocket doors are drawn inside their sleeves.
    piece(1836,0,2.767,13.168,13.585)
    piece(5368,2.767,5.10,13.168,13.585,6.67)
    piece(5369,5.10,5.558,13.168,13.585)
    piece(5367,5.183,5.558,13.585,18.585)
    piece(1885,0,5.558,18.585,18.945)
    piece(3153,11.308,11.668,12.655,13.055)
    piece(3154,11.308,11.668,15.722,16.46)
    piece(3155,11.308,11.668,13.055,15.722,6.67)
    piece(1903,5.558,8.225,18.585,18.945,6.67)
    piece(5371,8.225,9.725,18.585,18.945)
    piece(5372,9.725,11.308,16.043,16.46)
    scene['objects'][5372]['name']='Hall linen cabinet north wall'
    piece(5373,9.725,10.096,16.46,21.0153)
    scene['objects'][5373]['name']='Primary bath vanity backing'
    for tag,index in [('D18',5370),('D08',4123),('D09',3159)]:
        piece(index,*doors[tag]['staged'],.02,6.6)

    scene['design_revision']['owner_changes_21']={
        'date':'2026-12-15',
        'changes':['Separate bedroom entrances to the walk-in closet and primary bathroom. Both doors slide into the wall.',
                   'Turn the toilet toward the walk-in shower. Leave the floor between the toilet, shower and double vanity open.',
                   'Move both basins 18″ toward the toilet. Keep the tub under the window and give the hall its own linen cabinet.']}
    scene['design_revision']['owner_changes_22']={
        'date':'2026-12-15',
        'changes':['Move both basins another 12″ toward the toilet, keeping the 66″ countertop and both mirrors.',
                   'Move the 32″ bathroom pocket door about 30″ to the back line of the closet. Slide the leaf west, clear of the plumbing.',
                   'Extend the bedroom flooring to the new threshold. Keep the separate closet entry and the hall linen cabinet.']}
    design['views']['A0'].update(title='A shorter entry and a more balanced vanity wall.',
        text='From the bedroom, take the pocket door straight into the bathroom. The 58″ tub sits under the '
             'window and skylight. The window has satin obscure glass in a white frame, without grid bars. '
             'Oak-framed mirrors hang above the double vanity on the white wall. Both sinks moved another 12″ toward the toilet. '
             'The pocket door now lines up with the closet’s back wall, about 4″ before the counter begins. The toilet faces '
             'the shower with no divider at either side. The walk-in closet has its own bedroom door. '
             'This layout revises the primary suite on sheet A2.1. Confirm splash control and drainage before construction.',
        opening='D08')

def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from apply_revisions_web import size_labels
    scene = sitedata.load_scene()
    data = sitedata.load_measurements()
    design = sitedata.load_design()
    classification = sitedata.load_classification()
    apply(scene, data, design, classification)
    labels = size_labels(data)
    for n in scene['tour']['nodes'] + scene.get('rooms', []):
        if n.get('id') in labels:
            n['size'] = labels[n['id']]
    sitedata.save_measurements(data)
    sitedata.save_scene(scene)
    sitedata.save_classification(classification)
    sitedata.save_design(design)

if __name__ == '__main__':
    main()
