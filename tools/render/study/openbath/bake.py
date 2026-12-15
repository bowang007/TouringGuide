"""Bake a cropped 3D cutaway. Clip copies, leaving the lit house in the scene."""
import sys
from pathlib import Path
import bmesh
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bl.common import FT
import bake_web as web

classify=web.classify
copy=web.evaluated_copy
def zone(ob,objects,bounds):
    x0,x1,y0,y1,z0,z1=bounds
    if x0>=11.52 or x1<=-.18 or z0>=28.52 or z1<=13.12 or y1<-.09 or y0>4.54:
        return None,'outside suite'
    if ob.name.startswith(('0000 Foundation','A1 ','Shared bath door','B4 ','Painted skirting — Shared','Primary suite entry ')):
        return None,'next room'
    if z0>20.20 and x0>=10.06:
        return None,'beside shared bath'
    cls,region=classify(ob,objects,bounds)
    if cls in ('exterior','landscape','ceiling','decor_high'):
        return None,'not in cutaway'
    if ob.name.startswith(('Suite study east panel','Suite study east bead')):
        cls='wall'
    return cls,'suite'

def clipped(ob,depsgraph,coll):
    cp=copy(ob,depsgraph,coll)
    if not cp.data.polygons:
        return cp
    x0,x1,y0,y1,z0,z1=web.world_bbox_ft(ob)
    max_x=10.06 if z0>20.2 else 11.52
    top=4.54
    planes=[(0,-.18,-1,x0),(0,max_x,1,x1),(1,-28.52,-1,-z1),(1,-13.12,1,-z0),
            (2,-.09,-1,y0),(2,top,1,y1)]
    cuts=[(k,at,side) for k,at,side,v in planes if side*(v-at)>.0001]
    if cuts:
        bm=bmesh.new()
        bm.from_mesh(cp.data)
        for k,at,side in cuts:
            if not bm.faces:
                break
            point=Vector((0,0,0))
            normal=Vector((0,0,0))
            point[k],normal[k]=at*FT,side
            result=bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),
                  dist=1e-6,plane_co=point,plane_no=normal,clear_outer=True)
            edges=[e for e in result['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and e.is_valid and e.is_boundary]
            if edges and len(edges)<300:
                bmesh.ops.holes_fill(bm,edges=edges,sides=0)
        bm.normal_update()
        bm.to_mesh(cp.data)
        bm.free()
        cp.data.update()
    return cp

web.classify=zone
web.evaluated_copy=clipped
web.main()
