# Export selected base mesh, preserving original edges and display triangles.
import bpy, json
from pathlib import Path
from uuid import uuid4
obj=bpy.context.active_object
if not obj or obj.type!='MESH': raise RuntimeError('Select a mesh')
if not bpy.data.filepath: raise RuntimeError('Save the Blender file first')
m=obj.data
m.calc_loop_triangles()
vertices=[]
for v in m.vertices:
    q=obj.matrix_world @ v.co
    vertices.append([q.x,q.z,-q.y])
data={'schema_version':1,'vertices':vertices,'faces':[list(f.vertices) for f in m.polygons],'edges':[list(e.vertices) for e in m.edges],'triangles':[list(t.vertices) for t in m.loop_triangles]}
path=Path(bpy.path.abspath('//')) / ('review_'+uuid4().hex+'.json')
with path.open('x',encoding='utf-8') as f: json.dump(data,f,separators=(',',':'),allow_nan=False)
print(path)
