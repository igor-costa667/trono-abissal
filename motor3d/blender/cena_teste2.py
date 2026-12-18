# Cena de teste v2 (17/12/2026): esqueleto gerado (TRELLIS, referência em T-pose) e filhote gerado (referência de filhote real),
# os dois com ossos montados no Blender; personagem do VRoid com a mão fechada na tocha. Animação por keyframes, sem Mixamo.
# Exporta glb/esqueleto.glb e glb/filhote.glb (o VRoid sai do cena_vroid.py). Uso: python3 cena_teste2.py <pasta>
import bpy, sys, math, mathutils, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import poses as P
V = mathutils.Vector; W = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = 150
def traz(arq):
    with bpy.data.libraries.load(arq, link=False) as (a, b): b.objects = a.objects
    for o in b.objects:
        if o is not None: sc.collection.objects.link(o)
traz(f'{W}/esqueleto3.blend'); traz(f'{W}/filhote3.blend'); traz(f'{W}/ren_rig.blend')
esq, fil = bpy.data.objects['Esqueleto'], bpy.data.objects['Lobo']; fil.name = 'Filhote'
for o in (esq, fil): o.rotation_mode = 'XYZ'
esq.location = (0.7, 0, 0); esq.rotation_euler = (0, 0, math.radians(-90))
k = 0.32 / 1.22; fil.scale = (k, k, k); fil.location = (-1.3, 0.55, 0); fil.rotation_euler = (0, 0, math.radians(-15))
bpy.context.view_layer.update()
pre = P.p(upper_arm_L=(.3, -.5, -.5), forearm_L=(.2, -1, .1), upper_arm_R=(-.3, -.5, -.5), forearm_R=(-.2, -1, .1),
          chest=(0, -.12, 1), head=(0, -.2, 1), thigh_L=(.1, -.25, -1), thigh_R=(-.08, .2, -1), shin_R=(-.03, .3, -1))
e = P.espelha
# ---------- Ren (modelo próprio) com a mão direita fechada na tocha
ren = bpy.data.objects['Ren']; ren.rotation_mode = 'XYZ'; ren.location = (-0.55, 0, 0); ren.rotation_euler = (0, 0, math.radians(90))
bpy.context.view_layer.update()
def F(po): return dict(po) | {'fecha': ('R',)}
P.aplica(ren, F(P.BASE))
def mat(nome, cor, emis=0):
    m = bpy.data.materials.new(nome); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor
    if emis: b.inputs['Emission Color'].default_value = cor; b.inputs['Emission Strength'].default_value = emis
    return m
RB = ren.pose.bones; MW = ren.matrix_world
mao = RB['hand.R']; Rm = MW.to_3x3() @ mao.matrix.to_3x3() @ mao.bone.matrix_local.to_3x3().inverted()
d1 = RB['dedos1.R']; base_d = MW @ d1.head
palma = (Rm @ V((1, 0, 0))).normalized(); frente = (Rm @ V((0, -1, 0))).normalized()
centro = base_d + palma * 0.03 + (MW.to_3x3() @ (d1.matrix.to_3x3().col[1])).normalized() * 0.005
eixo = (frente + V((0, 0, .25))).normalized()
pecas = []
for forma, r, prof, off, m in (('cyl', .015, .46, .1, mat('madeira', (0.18, 0.1, 0.05, 1))), ('cyl', .027, .08, .34, mat('pano', (.12, .09, .06, 1))),
                               ('cone', .04, .15, .44, mat('fogo', (1, .38, .05, 1), 6)), ('cone', .022, .09, .42, mat('miolo', (1, .8, .3, 1), 10))):
    if forma == 'cyl': bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=prof, location=centro + eixo * off)
    else: bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=r, depth=prof, location=centro + eixo * off)
    o = bpy.context.object; o.rotation_euler = eixo.to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(m); pecas.append(o)
for o in pecas:
    mw = o.matrix_world.copy(); o.parent = ren; o.parent_type = 'BONE'; o.parent_bone = 'hand.R'; o.matrix_world = mw
P.anima(ren, [(q, F(po)) for q, po in [(1, P.GUARDA), (34, P.GUARDA), (44, P.ATINGIDO), (52, P.ATINGIDO), (68, P.GUARDA), (82, P.GOLPE_ARMA),
              (90, P.GOLPE_FIM), (100, P.GOLPE_FIM), (116, P.OFEGANTE), (150, P.OFEGANTE)]], 'ren_teste')
for q, x in ((1, -.55), (40, -.55), (48, -.7), (78, -.7), (90, -.45), (150, -.45)):
    ren.location.x = x; ren.keyframe_insert('location', index=0, frame=q)
P.anima(esq, [(1, pre), (24, pre), (34, e(P.GOLPE_ARMA)), (42, e(P.GOLPE_FIM)), (56, e(P.GOLPE_FIM)), (74, pre),
              (90, pre), (96, P.ATINGIDO), (106, P.ATINGIDO), (122, P.OFEGANTE), (150, P.OFEGANTE)], 'esqueleto_teste')
for q, x in ((1, .75), (30, .75), (42, .55), (80, .55), (92, .5), (104, .95), (150, 1.0)):
    esq.location.x = x; esq.keyframe_insert('location', index=0, frame=q)
# filhote: abaixa a cabeça, encolhe a cauda e recua quando o esqueleto ataca; depois levanta a cabeça e olha
FP = fil.pose.bones
def gira(n, eixo, graus):
    pb = FP.get(n)
    if not pb: return
    bpy.context.view_layer.update(); M = pb.matrix.copy()
    R = mathutils.Matrix.Rotation(math.radians(graus), 4, eixo); T = mathutils.Matrix.Translation(M.translation)
    pb.matrix = T @ R @ T.inverted() @ M
def fpose(q, cab, cauda, perna=0):
    for b in FP: b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = (1, 0, 0, 0)
    bpy.context.view_layer.update()
    gira('tripo::Head_0', 'Y', cab); gira('bone_19', 'Y', -cauda * .5); gira('tripo::Tail_0', 'Y', -cauda)
    gira('tripo::0_Left_Limb_0', 'Y', perna); gira('tripo::0_Right_Limb_0', 'Y', -perna * .6)
    bpy.context.view_layer.update()
    for b in FP: b.keyframe_insert('rotation_quaternion', frame=q)
fil.animation_data_create(); fil.animation_data.action = bpy.data.actions.new('filhote_teste')
for q, cab, cauda, perna in ((1, 0, 0, 0), (36, 0, 0, 0), (44, 22, 30, 10), (50, 22, 30, -12), (56, 22, 30, 8), (70, 22, 30, 0),
                             (100, -12, 0, 0), (150, -8, -10, 0)):
    fpose(q, cab, cauda, perna)
for q, x, y in ((1, -1.3, .55), (36, -1.3, .55), (56, -1.7, .7), (150, -1.7, .7)):
    fil.location = (x, y, 0); fil.keyframe_insert('location', frame=q)
os.makedirs(f'{W}/glb', exist_ok=True)
for a, nome in ((esq, 'esqueleto'), (fil, 'filhote'), (ren, 'ren')):
    bpy.ops.object.select_all(action='DESELECT'); a.select_set(True)
    for ch in a.children_recursive: ch.select_set(True)
    bpy.context.view_layer.objects.active = a
    for act in bpy.data.actions: act.use_fake_user = False
    bpy.ops.export_scene.gltf(filepath=f'{W}/glb/{nome}.glb', export_format='GLB', use_selection=True, export_animations=True,
                              export_animation_mode='ACTIVE_ACTIONS', export_apply=False, export_yup=True,
                              export_image_format='JPEG', export_jpeg_quality=88, export_lights=False)
bpy.ops.wm.save_as_mainfile(filepath=f'{W}/cena_teste2.blend'); print('ok cena2')
