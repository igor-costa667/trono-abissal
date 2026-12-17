# Monta o esqueleto de animação num lobo gerado (Tripo / Hunyuan3D / TRELLIS) com os MESMOS ossos do Vorgath,
# para o motor atual (criatura3d.js) animar com os movimentos de lobo que já existem (rosna, uivo, bote, corre, recua...).
# As juntas vêm do esqueleto do Vorgath em proporção à caixa do corpo e são ajustadas à caixa do modelo novo.
# Uso: python3 rig_lobo.py <modelo.glb> <saida.glb> [--frente=+x|-x|+y|-y] [--ombro=0.45] [--faces=40000]
import bpy, sys, json, math, mathutils, os
V = mathutils.Vector
args = [a for a in sys.argv[sys.argv.index('--') + 1:]] if '--' in sys.argv else sys.argv[1:]
pos = [a for a in args if not a.startswith('--')]; opt = dict(a[2:].split('=') for a in args if a.startswith('--'))
entrada, saida = pos[-2], pos[-1]
frente = opt.get('frente', '+x'); ombro = float(opt.get('ombro', '0.45')); faces = int(opt.get('faces', '40000'))
AQUI = os.path.dirname(os.path.abspath(__file__)); REF = os.path.join(AQUI, '..', 'modelos', 'vorgath.glb')
def caixa(objs):
    mn = V((1e9,) * 3); mx = -mn
    for o in objs:
        for v in o.data.vertices:
            w = o.matrix_world @ v.co; mn = V(map(min, mn, w)); mx = V(map(max, mx, w))
    return mn, mx
# 1) esqueleto de referência (Vorgath) em proporção à caixa do corpo
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=REF)
ra = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
rm = [o for o in bpy.data.objects if o.type == 'MESH' and not o.name.startswith('Icosphere')]
mn, mx = caixa(rm); tam = mx - mn
ossos = []
for b in ra.data.bones:
    h = ra.matrix_world @ b.head_local; t = ra.matrix_world @ b.tail_local
    ossos.append((b.name, b.parent.name if b.parent else None, [(h[i] - mn[i]) / tam[i] for i in range(3)], [(t[i] - mn[i]) / tam[i] for i in range(3)]))
# 2) modelo novo: junta, orienta (frente em +x, como o Vorgath), põe no chão e na escala
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=entrada)
for o in [o for o in bpy.data.objects if o.type == 'ARMATURE' or o.name.startswith('Icosphere')]: bpy.data.objects.remove(o)
ms = [o for o in bpy.data.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for o in ms: o.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
if len(ms) > 1: bpy.ops.object.join()
me = bpy.context.object; me.name = 'Lobo_corpo'; me.parent = None
gira = {'+x': 0, '-x': math.pi, '+y': -math.pi / 2, '-y': math.pi / 2}[frente]
me.rotation_euler = (0, 0, gira); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
mn2, mx2 = caixa([me])
# escala: altura do ombro = fração do Vorgath (ombro ~ altura das juntas 'Spine_2') da altura total
alt_ombro_ref = [o for o in ossos if o[0].endswith('Spine_2')][0][2][2]
k = ombro / ((mx2.z - mn2.z) * alt_ombro_ref)
me.scale = (k, k, k); me.location = -V((mn2.x, (mn2.y + mx2.y) / 2, mn2.z)) * k
bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
if len(me.data.polygons) > faces:
    d = me.modifiers.new('d', 'DECIMATE'); d.ratio = faces / len(me.data.polygons); bpy.ops.object.modifier_apply(modifier='d')
mn2, mx2 = caixa([me]); tam2 = mx2 - mn2
# 3) esqueleto com os nomes do Tripo, juntas em proporção à caixa nova
arm = bpy.data.objects.new('Lobo', bpy.data.armatures.new('Lobo_ossos')); bpy.context.scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
for n, p, h, t in ossos:
    b = arm.data.edit_bones.new(n); b.head = V([mn2[i] + h[i] * tam2[i] for i in range(3)]); b.tail = V([mn2[i] + t[i] * tam2[i] for i in range(3)])
    if (b.tail - b.head).length < 1e-4: b.tail = b.head + V((0, 0, .02))
for n, p, h, t in ossos:
    if p: arm.data.edit_bones[n].parent = arm.data.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='DESELECT'); me.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
try: bpy.ops.object.parent_set(type='ARMATURE_AUTO')
except Exception as e: print('pesos automáticos falharam:', e); bpy.ops.object.parent_set(type='ARMATURE_ENVELOPE')
sem = sum(1 for v in me.data.vertices if not v.groups); print('vertices sem osso', sem, 'de', len(me.data.vertices))
# 4) volta à escala do Vorgath no motor (o motor multiplica pelo 'tamanho'): ombro 1,22 = tamanho 1
kk = 1.22 / ombro; arm.scale = (kk, kk, kk)
bpy.ops.object.select_all(action='SELECT'); bpy.context.view_layer.objects.active = arm
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.export_scene.gltf(filepath=saida, export_format='GLB', export_skins=True, export_animations=False, export_yup=True,
                          export_image_format='JPEG', export_jpeg_quality=85, export_apply=False)
bpy.ops.wm.save_as_mainfile(filepath=saida.replace('.glb', '.blend'))
print('ok lobo', saida, 'tamanho no motor =', round(ombro / 1.22, 3))
