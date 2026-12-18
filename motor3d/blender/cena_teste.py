# Cena de teste (5 s) no Blender: masmorra, Ren com tocha, esqueleto atacando, filhote recuando.
# Animação toda por keyframes (poses.py), sem Mixamo. Salva o .blend e exporta cada personagem em .glb com a animação.
# Uso: python3 cena_teste.py <pasta de trabalho>
import bpy, sys, math, mathutils, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import poses, comum
V = mathutils.Vector; W = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = 150
def traz(arq):
    with bpy.data.libraries.load(arq, link=False) as (a, b): b.objects = a.objects
    for o in b.objects:
        if o is not None: sc.collection.objects.link(o)
    return [o for o in b.objects if o is not None]
traz(f'{W}/ren_rig.blend'); traz(f'{W}/esqueleto.blend'); traz(f'{W}/filhote.blend')
ren, esq, fil = bpy.data.objects['Ren'], bpy.data.objects['Esqueleto'], bpy.data.objects['Filhote']
ren.location = (-0.55, 0, 0); ren.rotation_euler = (0, 0, math.radians(90))
esq.location = (0.7, 0, 0); esq.rotation_euler = (0, 0, math.radians(-90))
fil.location = (-1.3, 0.55, 0); fil.rotation_euler = (0, 0, math.radians(-15))
bpy.context.view_layer.update()
# ---------- tocha na mão direita do Ren (cabo de madeira, pano enrolado e fogo com luz)
def mat(nome, cor, emis=0, rug=0.8):
    m = bpy.data.materials.new(nome); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor; b.inputs['Roughness'].default_value = rug
    if emis: b.inputs['Emission Color'].default_value = cor; b.inputs['Emission Strength'].default_value = emis
    return m
poses.aplica(ren, poses.BASE)
hb = ren.pose.bones['hand.R']; Mh = ren.matrix_world @ hb.matrix
eixo = (Mh.to_3x3() @ V((0, 0, -1))).normalized()          # a tocha sai perpendicular à mão
base = Mh @ V((0, hb.length * 0.55, 0))
tocha = []
bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.016, depth=0.5, location=base + eixo * 0.12); c = bpy.context.object
c.rotation_euler = eixo.to_track_quat('Z', 'Y').to_euler(); c.data.materials.append(mat('madeira', (0.18, 0.1, 0.05, 1))); tocha.append(c)
bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.03, depth=0.09, location=base + eixo * 0.36); p = bpy.context.object
p.rotation_euler = c.rotation_euler; p.data.materials.append(mat('pano', (0.12, 0.09, 0.06, 1))); tocha.append(p)
bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.045, depth=0.16, location=base + eixo * 0.47); f = bpy.context.object
f.rotation_euler = c.rotation_euler; f.data.materials.append(mat('fogo', (1.0, 0.38, 0.05, 1), 6)); tocha.append(f)
bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.025, depth=0.1, location=base + eixo * 0.45); f2 = bpy.context.object
f2.rotation_euler = c.rotation_euler; f2.data.materials.append(mat('miolo', (1.0, 0.8, 0.3, 1), 10)); tocha.append(f2)
luz = bpy.data.objects.new('luz_tocha', bpy.data.lights.new('luz_tocha', 'POINT')); sc.collection.objects.link(luz)
luz.location = base + eixo * 0.5; luz.data.color = (1, 0.55, 0.2); luz.data.energy = 90; luz.data.shadow_soft_size = 0.1; tocha.append(luz)
for o in tocha:
    mw = o.matrix_world.copy(); o.parent = ren; o.parent_type = 'BONE'; o.parent_bone = 'hand.R'; o.matrix_world = mw
for q in range(1, 151, 4):   # fogo tremendo
    luz.data.energy = 70 + 40 * abs(math.sin(q * 1.7) * math.cos(q * 0.6)); luz.data.keyframe_insert('energy', frame=q)
# ---------- masmorra: chão e parede de pedra, pilares, luz fria de fundo
def pedra(nome, esc):
    m = bpy.data.materials.new(nome); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    br = nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = esc
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], br.inputs['Vector'])
    br.inputs['Color1'].default_value = (0.09, 0.085, 0.08, 1); br.inputs['Color2'].default_value = (0.055, 0.05, 0.05, 1)
    br.inputs['Mortar'].default_value = (0.015, 0.013, 0.012, 1); br.inputs['Mortar Size'].default_value = 0.025
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 25
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 0.6
    nt.links.new(br.outputs['Color'], mx.inputs[6]); nt.links.new(nz.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.6
    nt.links.new(br.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = 0.9; return m
bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 1, 0)); chao = bpy.context.object; chao.data.materials.append(pedra('chao', 1.4))
bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 2.6, 3)); par = bpy.context.object; par.rotation_euler = (math.radians(90), 0, 0); par.data.materials.append(pedra('parede', 2.2))
for x in (-2.4, 2.4):
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.28, depth=4, location=(x, 2.1, 2)); pl = bpy.context.object; pl.data.materials.append(pedra('pilar', 3))
w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = (0.01, 0.01, 0.018, 1)
lua = bpy.data.objects.new('fria', bpy.data.lights.new('fria', 'SUN')); sc.collection.objects.link(lua); lua.rotation_euler = (math.radians(50), 0, math.radians(150))
lua.data.energy = 1.4; lua.data.color = (0.55, 0.65, 1)
rec = bpy.data.objects.new('recorte', bpy.data.lights.new('recorte', 'AREA')); sc.collection.objects.link(rec); rec.location = (0, 2.2, 2.4)
rec.rotation_euler = (math.radians(-60), 0, 0); rec.data.energy = 260; rec.data.size = 3; rec.data.color = (0.6, 0.5, 1)
# ---------- animação (quadro, pose)
P = poses; e = P.espelha
pre_esq = P.p(upper_arm_L=(.3, -.5, -.5), forearm_L=(.2, -1, .1), upper_arm_R=(-.3, -.5, -.5), forearm_R=(-.2, -1, .1),
              chest=(0, -.12, 1), head=(0, -.2, 1), thigh_L=(.1, -.25, -1), thigh_R=(-.08, .2, -1), shin_R=(-.03, .3, -1))
P.anima(ren, [(1, P.GUARDA), (14, P.RESPIRA | {}) if False else (14, P.GUARDA), (34, P.GUARDA), (44, P.ATINGIDO), (52, P.ATINGIDO),
              (68, P.GUARDA), (82, P.GOLPE_ARMA), (90, P.GOLPE_FIM), (100, P.GOLPE_FIM), (116, P.OFEGANTE), (150, P.OFEGANTE)], 'ren_teste')
P.anima(esq, [(1, pre_esq), (24, pre_esq), (34, e(P.GOLPE_ARMA)), (42, e(P.GOLPE_FIM)), (56, e(P.GOLPE_FIM)), (74, pre_esq),
              (90, pre_esq), (96, P.ATINGIDO), (106, P.ATINGIDO), (122, P.OFEGANTE), (150, P.OFEGANTE)], 'esqueleto_teste')
# passos: o esqueleto avança no ataque e é jogado para trás pela tocha
for q, x in ((1, .75), (30, .75), (42, .55), (80, .55), (92, .5), (104, .95), (150, 1.0)):
    esq.location.x = x; esq.keyframe_insert('location', index=0, frame=q)
for q, x in ((1, -.55), (40, -.55), (48, -.7), (78, -.7), (90, -.45), (150, -.45)):
    ren.location.x = x; ren.keyframe_insert('location', index=0, frame=q)
# filhote: encolhe e recua quando o esqueleto ataca, depois para e olha
fil.animation_data_create(); fil.animation_data.action = bpy.data.actions.new('filhote_teste')
for q, x, y in ((1, -1.3, .55), (36, -1.3, .55), (56, -1.75, .7), (150, -1.75, .7)):
    fil.location = (x, y, 0); fil.keyframe_insert('location', frame=q)
FP = fil.pose.bones
def fpose(q, cab, cauda):
    for n in FP.keys():
        FP[n].rotation_mode = 'XYZ'; FP[n].rotation_euler = (0, 0, 0)
    FP['tripo::Head_0'].rotation_euler = (0, 0, math.radians(cab)); FP['tripo::Tail_0'].rotation_euler = (0, 0, math.radians(cauda))
    for n in ('tripo::Head_0', 'tripo::Tail_0'): FP[n].keyframe_insert('rotation_euler', frame=q)
for q, cab, cauda in ((1, 0, 0), (36, 0, 0), (44, -25, 35), (70, -25, 35), (100, 10, 10), (150, 5, 5)): fpose(q, cab, cauda)
# ---------- câmeras com cortes
def cam(nome, loc, alvo, lente):
    c = bpy.data.objects.new(nome, bpy.data.cameras.new(nome)); sc.collection.objects.link(c); c.location = loc; c.data.lens = lente
    c.rotation_euler = (V(alvo) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); return c
c1 = cam('geral', (0.1, -4.2, 1.25), (0, 0.4, 0.85), 30)
c2 = cam('ombro', (-2.1, -1.5, 1.5), (0.2, 0.1, 1.0), 26)
c3 = cam('close', (0.9, -2.3, 1.3), (-0.1, 0, 1.1), 32)
for q, c in ((1, c1), (40, c2), (76, c3), (104, c1)):
    mk = sc.timeline_markers.new(c.name, frame=q); mk.camera = c
sc.camera = c1
comum.eevee(); sc.eevee.taa_render_samples = 16
sc.render.image_settings.file_format = 'PNG'
bpy.ops.wm.save_as_mainfile(filepath=f'{W}/cena_teste.blend')
# ---------- exporta cada personagem com a animação (para o teste A no motor atual)
# o glTF não leva nós procedurais: a cor do filhote vira uma textura nova e o osso vira cor fixa
import numpy as np
fm = [m for m in bpy.data.objects['Filhote_corpo'].data.materials if m and m.name.startswith('tripo')][0]
nt = fm.node_tree; tex = [n for n in nt.nodes if n.type == 'TEX_IMAGE' and 'normal' not in n.image.name.lower()][0]
im = tex.image; px = np.array(im.pixels[:], dtype=np.float32).reshape(-1, 4)
lum = px[:, 0] * .2126 + px[:, 1] * .7152 + px[:, 2] * .0722; k = np.clip(lum / 0.2, 0, 1)[:, None]
c0, c1 = np.array([0.16, 0.155, 0.15]), np.array([0.62, 0.6, 0.56])
px[:, :3] = c0 + (c1 - c0) * k
im2 = bpy.data.images.new('filhote_cinza', im.size[0], im.size[1]); im2.pixels = px.ravel().tolist()
im2.filepath_raw = f'{W}/filhote_cinza.png'; im2.file_format = 'PNG'; im2.save()
for a in (ren, esq, fil):
    bpy.ops.object.select_all(action='DESELECT'); a.select_set(True)
    for ch in a.children_recursive: ch.select_set(True)
    # deixa só a ação deste personagem (senão o glb leva as ações de todos)
    for act in bpy.data.actions: act.use_fake_user = False
    guarda = {}
    if a is fil:
        t2 = nt.nodes.new('ShaderNodeTexImage'); t2.image = im2
        bs = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; velho = bs.inputs['Base Color'].links[0].from_socket
        nt.links.new(t2.outputs['Color'], bs.inputs['Base Color'])
    if a is esq:
        mo = bpy.data.materials['osso_velho'].node_tree; bs = mo.nodes['Principled BSDF']
        for l in list(bs.inputs['Base Color'].links): mo.links.remove(l)
        bs.inputs['Base Color'].default_value = (0.62, 0.56, 0.43, 1)
    bpy.ops.export_scene.gltf(filepath=f'{W}/glb/{a.name.lower()}.glb', export_format='GLB', use_selection=True,
                              export_animations=True, export_animation_mode='ACTIVE_ACTIONS', export_apply=False, export_yup=True,
                              export_image_format='JPEG', export_jpeg_quality=85, export_lights=False)
    if a is fil: nt.links.new(velho, bs.inputs['Base Color'])
print('ok cena')
