# Ren no Blender: importa o modelo do Ren (Hunyuan pintado), monta o esqueleto de animação e liga a malha aos ossos.
# Uso: python3 rig_ren.py <ren_pintado.glb> <saida.blend>
import bpy, sys, mathutils
glb, saida = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
me.name = 'Ren_corpo'
# junta pontas soltas e limpa a malha (o pintado veio de vários pedaços)
bpy.context.view_layer.objects.active = me; me.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0005); bpy.ops.object.mode_set(mode='OBJECT')
print('vertices', len(me.data.vertices))
def B(x, y, z): return mathutils.Vector((x, -z, y))   # glTF (Y em cima) -> Blender (Z em cima)
ossos = {  # nome: (cabeça, cauda, pai) em glTF, metros
 'hips': ((0, .80, .04), (0, .90, .04), None),
 'spine': ((0, .90, .04), (0, 1.08, .03), 'hips'),
 'chest': ((0, 1.08, .03), (0, 1.30, .02), 'spine'),
 'neck': ((0, 1.30, .02), (0, 1.39, .02), 'chest'),
 'head': ((0, 1.39, .02), (0, 1.64, .02), 'neck'),
 'mochila': ((0, 1.20, -.12), (0, 1.40, -.14), 'chest'),
}
for s, k in (('L', 1), ('R', -1)):
    ossos |= {
     f'shoulder.{s}': ((.04*k, 1.28, .02), (.18*k, 1.25, .02), 'chest'),
     f'upper_arm.{s}': ((.18*k, 1.25, .02), (.275*k, 1.075, .035), f'shoulder.{s}'),
     f'forearm.{s}': ((.275*k, 1.075, .035), (.37*k, .90, .055), f'upper_arm.{s}'),
     f'hand.{s}': ((.37*k, .90, .055), (.42*k, .80, .065), f'forearm.{s}'),
     f'thigh.{s}': ((.095*k, .80, .04), (.115*k, .42, .04), 'hips'),
     f'shin.{s}': ((.115*k, .42, .04), (.125*k, .10, .03), f'thigh.{s}'),
     f'foot.{s}': ((.125*k, .10, .03), (.13*k, .03, .14), f'shin.{s}'),
    }
arm = bpy.data.objects.new('Ren', bpy.data.armatures.new('Ren_esqueleto'))
bpy.context.scene.collection.objects.link(arm)
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode='EDIT')
eb = arm.data.edit_bones
for n, (h, t, p) in ossos.items():
    b = eb.new(n); b.head = B(*h); b.tail = B(*t)
for n, (h, t, p) in ossos.items():
    if p: eb[n].parent = eb[p]; eb[n].use_connect = (eb[n].head - eb[p].tail).length < 1e-4
    eb[n].roll = 0
bpy.ops.object.mode_set(mode='OBJECT')
# pesos automáticos (calor); se falhar, cai nos pesos por envelope
bpy.ops.object.select_all(action='DESELECT'); me.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
try:
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
except Exception as e:
    print('calor falhou', e); bpy.ops.object.parent_set(type='ARMATURE_ENVELOPE')
sem = sum(1 for v in me.data.vertices if not v.groups)
print('vertices sem osso', sem)
bpy.ops.wm.save_as_mainfile(filepath=saida)
