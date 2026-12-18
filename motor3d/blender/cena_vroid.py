# Mesma cena de teste com um personagem do VRoid no lugar do Ren: mesmas poses (poses.py), tocha na mão,
# expressões do rosto (raiva, susto, cansaço) e piscadas por keyframes. Exporta glb/ren_vroid.glb.
# Uso: python3 cena_vroid.py <personagem.blend do importa_vroid.py> <saida.glb>
import bpy, sys, math, mathutils, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import poses as P
V = mathutils.Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[-2]); saida = sys.argv[-1]
sc = bpy.context.scene; sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = 150
ren = bpy.data.objects['Ren']; ren.rotation_mode = 'XYZ'; ren.location = (-0.55, 0, 0); ren.rotation_euler = (0, 0, math.radians(90))
bpy.context.view_layer.update()
def mat(nome, cor, emis=0):
    m = bpy.data.materials.new(nome); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor
    if emis: b.inputs['Emission Color'].default_value = cor; b.inputs['Emission Strength'].default_value = emis
    return m
def F(pose): return dict(pose) | {'fecha': ('R',)}                 # a mão direita fica fechada na tocha
P.aplica(ren, F(P.BASE))
B_ = ren.pose.bones; MW = ren.matrix_world
idx1, mid1, mid2, lit1 = (MW @ B_[f'J_Bip_R_{n}'].head for n in ('Index1', 'Middle1', 'Middle2', 'Little1'))
mao = B_['J_Bip_R_Hand']; Rh = mao.matrix.to_3x3() @ mao.bone.matrix_local.to_3x3().inverted()
palma = (MW.to_3x3() @ Rh @ V((0, 0, -1))).normalized()
centro = (mid1 + mid2) / 2 + palma * 0.012                       # dentro do punho fechado
eixo = (idx1 - lit1).normalized()                                 # o cabo atravessa a mão do indicador ao mindinho
pecas = []
for forma, r, prof, off, m in (('cyl', .014, .46, .1, mat('madeira', (0.18, 0.1, 0.05, 1))), ('cyl', .026, .08, .34, mat('pano', (.12, .09, .06, 1))),
                               ('cone', .04, .15, .44, mat('fogo', (1, .38, .05, 1), 6)), ('cone', .022, .09, .42, mat('miolo', (1, .8, .3, 1), 10))):
    if forma == 'cyl': bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=prof, location=centro + eixo * off)
    else: bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=r, depth=prof, location=centro + eixo * off)
    o = bpy.context.object; o.rotation_euler = eixo.to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(m); pecas.append(o)
for o in pecas:
    mw = o.matrix_world.copy(); o.parent = ren; o.parent_type = 'BONE'; o.parent_bone = 'J_Bip_R_Hand'; o.matrix_world = mw
P.anima(ren, [(q, F(po)) for q, po in [(1, P.GUARDA), (34, P.GUARDA), (44, P.ATINGIDO), (52, P.ATINGIDO), (68, P.GUARDA), (82, P.GOLPE_ARMA),
              (90, P.GOLPE_FIM), (100, P.GOLPE_FIM), (116, P.OFEGANTE), (150, P.OFEGANTE)]], 'ren_vroid')
for q, x in ((1, -.55), (40, -.55), (48, -.7), (78, -.7), (90, -.45), (150, -.45)):
    ren.location.x = x; ren.keyframe_insert('location', index=0, frame=q)
# rosto: expressões e piscadas
face = [o for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys and any('Fcl_EYE_Close' in k.name for k in o.data.shape_keys.key_blocks)][0]
K = {k.name.split('.')[-1]: k for k in face.data.shape_keys.key_blocks}
def rosto(q, **v):
    for n in ('Fcl_ALL_Angry', 'Fcl_ALL_Surprised', 'Fcl_ALL_Sorrow', 'Fcl_EYE_Close', 'Fcl_MTH_A'):
        K[n].value = v.get(n, 0); K[n].keyframe_insert('value', frame=q)
for q, v in ((1, dict(Fcl_ALL_Angry=.6)), (19, dict(Fcl_ALL_Angry=.6)), (21, dict(Fcl_ALL_Angry=.6, Fcl_EYE_Close=1)), (23, dict(Fcl_ALL_Angry=.6)),
             (38, dict(Fcl_ALL_Angry=.6)), (43, dict(Fcl_ALL_Surprised=1)), (56, dict(Fcl_ALL_Surprised=1)), (64, dict(Fcl_ALL_Angry=.8)),
             (66, dict(Fcl_ALL_Angry=.8, Fcl_EYE_Close=1)), (68, dict(Fcl_ALL_Angry=.8)), (84, dict(Fcl_ALL_Angry=1, Fcl_MTH_A=.8)),
             (100, dict(Fcl_ALL_Angry=1, Fcl_MTH_A=.8)), (112, dict(Fcl_ALL_Sorrow=1, Fcl_MTH_A=.4)), (130, dict(Fcl_ALL_Sorrow=1, Fcl_MTH_A=.4)),
             (132, dict(Fcl_ALL_Sorrow=1, Fcl_EYE_Close=1, Fcl_MTH_A=.4)), (134, dict(Fcl_ALL_Sorrow=1, Fcl_MTH_A=.4)), (150, dict(Fcl_ALL_Sorrow=1, Fcl_MTH_A=.2))):
    rosto(q, **v)
bpy.ops.object.select_all(action='SELECT')
for o in bpy.data.objects:
    if o.type in ('CAMERA', 'LIGHT'): o.select_set(False)
bpy.ops.export_scene.gltf(filepath=saida, export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='SCENE',
                          export_apply=False, export_yup=True, export_image_format='JPEG', export_jpeg_quality=85, export_lights=False, export_morph=True)
bpy.ops.wm.save_as_mainfile(filepath=saida.replace('.glb', '.blend'))
print('ok vroid')
