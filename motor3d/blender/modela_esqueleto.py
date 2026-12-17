# Esqueleto morto-vivo do castelo (andares 6-7, lore) modelado no Blender, semi-realista: crânio, mandíbula, costelas,
# coluna, bacia e ossos longos, com os MESMOS ossos de animação do Ren (as poses de poses.py servem nele).
# Uso: python3 modela_esqueleto.py <saida.blend>
import bpy, bmesh, sys, math, mathutils
sys.path.insert(0, '/home/claude/trono-abissal/motor3d/blender')
saida = sys.argv[-1]
V = mathutils.Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
def B(x, y, z): return V((x, -z, y)) * 1.1     # mesmas juntas do Ren, 10% maior (1,80 m)
J = {'hips': (0, .80, .04), 'spine': (0, .90, .04), 'chest': (0, 1.08, .03), 'neck': (0, 1.30, .02), 'head': (0, 1.39, .02), 'topo': (0, 1.64, .02)}
for s, k in (('L', 1), ('R', -1)):
    J |= {f'ombro.{s}': (.04*k, 1.28, .02), f'ua.{s}': (.18*k, 1.25, .02), f'fa.{s}': (.275*k, 1.075, .035), f'mao.{s}': (.37*k, .90, .055),
          f'dedo.{s}': (.42*k, .80, .065), f'th.{s}': (.095*k, .80, .04), f'sh.{s}': (.115*k, .42, .04), f'pe.{s}': (.125*k, .10, .03), f'ponta.{s}': (.13*k, .03, .14)}
ossos = {'hips': ('hips', 'spine', None), 'spine': ('spine', 'chest', 'hips'), 'chest': ('chest', 'neck', 'spine'),
         'neck': ('neck', 'head', 'chest'), 'head': ('head', 'topo', 'neck')}
for s in 'LR':
    ossos |= {f'shoulder.{s}': (f'ombro.{s}', f'ua.{s}', 'chest'), f'upper_arm.{s}': (f'ua.{s}', f'fa.{s}', f'shoulder.{s}'),
              f'forearm.{s}': (f'fa.{s}', f'mao.{s}', f'upper_arm.{s}'), f'hand.{s}': (f'mao.{s}', f'dedo.{s}', f'forearm.{s}'),
              f'thigh.{s}': (f'th.{s}', f'sh.{s}', 'hips'), f'shin.{s}': (f'sh.{s}', f'pe.{s}', f'thigh.{s}'), f'foot.{s}': (f'pe.{s}', f'ponta.{s}', f'shin.{s}')}
arm = bpy.data.objects.new('Esqueleto', bpy.data.armatures.new('Esqueleto_ossos')); bpy.context.scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
for n, (h, t, p) in ossos.items():
    b = arm.data.edit_bones.new(n); b.head = B(*J[h]); b.tail = B(*J[t])
for n, (h, t, p) in ossos.items():
    if p: arm.data.edit_bones[n].parent = arm.data.edit_bones[p]; arm.data.edit_bones[n].use_connect = (h == ossos[p][1])
bpy.ops.object.mode_set(mode='OBJECT')
# ---------- peças (cada uma presa a um osso; no fim tudo vira uma malha só com pesos rígidos)
pecas = []
def guarda(o, osso):
    vg = o.vertex_groups.new(name=osso); vg.add([v.index for v in o.data.vertices], 1.0, 'REPLACE'); pecas.append(o); return o
def osso_longo(a, b, r, osso, nos=1.35):
    """osso longo: haste um pouco mais fina no meio, com as duas pontas (epífises) arredondadas"""
    a, b = V(a), V(b); d = b - a; L = d.length
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=L * .86, location=(a + b) / 2)
    o = bpy.context.object; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    bm = bmesh.new(); bm.from_mesh(o.data)
    for v in bm.verts:   # cintura no meio
        f = 1 - 0.28 * math.cos(v.co.z / (L * .43) * math.pi / 2) ** 2; v.co.x *= f; v.co.y *= f
    bm.to_mesh(o.data); bm.free(); guarda(o, osso)
    for pnt in (a + d * .06, b - d * .06):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=r * nos, location=pnt)
        e = bpy.context.object; e.scale = (1.15, 0.9, 0.8); guarda(e, osso)
def bola(c, r, osso, esc=(1, 1, 1), seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=c); o = bpy.context.object; o.scale = esc; return guarda(o, osso)
# crânio: caixa craniana + face + órbitas escuras + mandíbula + dentes
cab = B(0, 1.52, .03)
cr = bola(cab + V((0, .015, .025)), .1, 'head', (0.88, 1.15, 0.98), 24)
face = bola(cab + V((0, -.06, -.05)), .07, 'head', (1.0, 0.8, 1.05), 16)
olho_escuro = []
for k in (1, -1):
    o = bola(cab + V((.038 * k, -.1, -.03)), .027, 'head', (1, .7, .9), 12); olho_escuro.append(o)
nariz = bola(cab + V((0, -.128, -.065)), .012, 'head', (1, .6, 1.4), 8); olho_escuro.append(nariz)
mand = bola(cab + V((0, -.075, -.12)), .055, 'head', (1.05, 0.95, 0.45), 16)
dentes = []
for i in range(8):
    x = (i - 3.5) * .011
    bpy.ops.mesh.primitive_cube_add(size=.012, location=cab + V((x, -.128 + abs(x) * .6, -.093))); d = bpy.context.object; d.scale = (.8, .6, 1.3); dentes.append(guarda(d, 'head'))
# brilho vermelho no fundo das órbitas (morto-vivo)
brilhos = [bola(cab + V((.038 * k, -.115, -.03)), .009, 'head', (1, 1, 1), 8) for k in (1, -1)]
# coluna: vértebras do quadril ao pescoço
for i in range(14):
    t = i / 13; c = B(0, .82 + t * .55, .06 - .03 * t)
    osso = 'spine' if t < .35 else ('chest' if t < .85 else 'neck')
    bola(c, .022, osso, (1.3, 1.0, 0.7), 10)
# costelas: 6 pares de arcos que saem da coluna e voltam para o esterno
for i in range(6):
    z = 1.26 - i * .045; r = .13 - abs(i - 2) * .008
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=.0095, major_segments=28, minor_segments=6,
                                     location=B(0, z, .0)); o = bpy.context.object
    o.scale = (1.0, 0.75, 1); o.rotation_euler = (math.radians(-22), 0, 0)
    bm = bmesh.new(); bm.from_mesh(o.data)   # abre na frente (entre as costelas e o esterno)
    tira = [v for v in bm.verts if v.co.y < -r * .82]; bmesh.ops.delete(bm, geom=tira, context='VERTS'); bm.to_mesh(o.data); bm.free()
    guarda(o, 'chest')
bpy.ops.mesh.primitive_cube_add(size=1, location=B(0, 1.17, .11)); est = bpy.context.object; est.scale = (.03, .015, .17); guarda(est, 'chest')
# clavículas, escápulas e bacia
for k in (1, -1):
    osso_longo(B(.02 * k, 1.29, .07), B(.17 * k, 1.27, .03), .009, 'chest')
    bola(B(.1 * k, 1.2, -.07), .06, 'chest', (1, .25, 1.2), 12)
for k in (1, -1):   # bacia: duas asas do ílio inclinadas + sacro + ísquio
    w = bola(B(.075 * k, .86, .03), .075, 'hips', (0.45, 1.0, 1.0), 16); w.rotation_euler = (0, math.radians(-30 * k), math.radians(20 * k))
    bola(B(.06 * k, .76, .0), .03, 'hips', (1, 1, .8), 10)
bola(B(0, .82, .08), .04, 'hips', (0.9, 0.6, 1.3), 12)
bola(B(0, .74, -.03), .022, 'hips', (1.6, .7, .7), 10)
# braços e pernas
for s, k in (('L', 1), ('R', -1)):
    osso_longo(B(*J[f'ua.{s}']), B(*J[f'fa.{s}']), .016, f'upper_arm.{s}')
    a, b = B(*J[f'fa.{s}']), B(*J[f'mao.{s}'])
    osso_longo(a + V((.008 * k, 0, 0)), b + V((.008 * k, 0, 0)), .01, f'forearm.{s}', 1.5)
    osso_longo(a - V((.008 * k, 0, 0)), b - V((.008 * k, 0, 0)), .009, f'forearm.{s}', 1.5)
    m = B(*J[f'mao.{s}']); d = (B(*J[f'dedo.{s}']) - m)
    bola(m + d * .25, .022, f'hand.{s}', (1, .6, 1.2), 10)
    for f in range(4):   # dedos
        lado = V((0, -1, 0)).cross(d).normalized() * (f - 1.5) * .011
        osso_longo(m + d * .4 + lado, m + d * 1.25 + lado + V((0, -.01, 0)), .004, f'hand.{s}', 1.5)
    osso_longo(B(*J[f'th.{s}']), B(*J[f'sh.{s}']), .02, f'thigh.{s}')
    osso_longo(B(*J[f'sh.{s}']), B(*J[f'pe.{s}']), .016, f'shin.{s}')
    bola(B(*J[f'sh.{s}']) + V((0, -.03, .0)), .022, f'shin.{s}', (1, .7, 1), 10)   # patela
    p = B(*J[f'pe.{s}']); q = B(*J[f'ponta.{s}'])
    bola(p + V((0, .01, -.03)), .03, f'foot.{s}', (1, 1.3, .7), 10)
    for f in range(4):
        lado = V((k * (f - 1.5) * .012, 0, 0))
        osso_longo(p + V((0, -.01, -.06)) + lado, q + V((0, -.02, -.04)) + lado * 1.4, .006, f'foot.{s}', 1.4)
# ---------- materiais: osso velho (cor amarelada com manchas), órbitas escuras, brilho vermelho
def mat_osso():
    m = bpy.data.materials.new('osso_velho'); nt = m.node_tree; bs = nt.nodes['Principled BSDF']
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 18; nz.inputs['Detail'].default_value = 8
    cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color = (0.32, 0.27, 0.19, 1); cr.color_ramp.elements[0].position = 0.35
    cr.color_ramp.elements[1].color = (0.78, 0.72, 0.58, 1); cr.color_ramp.elements[1].position = 0.62
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], bs.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35
    nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], bs.inputs['Normal'])
    bs.inputs['Roughness'].default_value = 0.7; return m
def mat_cor(nome, cor, emis=0):
    m = bpy.data.materials.new(nome); bs = m.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = cor
    bs.inputs['Roughness'].default_value = 0.9
    if emis: bs.inputs['Emission Color'].default_value = cor; bs.inputs['Emission Strength'].default_value = emis
    return m
mo, me_esc, mv = mat_osso(), mat_cor('orbita', (0.02, 0.015, 0.012, 1)), mat_cor('brilho', (1, 0.08, 0.02, 1), 6)
for o in pecas: o.data.materials.append(mo)
for o in olho_escuro: o.data.materials.clear(); o.data.materials.append(me_esc)
for o in brilhos: o.data.materials.clear(); o.data.materials.append(mv)
# ---------- junta tudo numa malha só, suaviza e liga ao esqueleto
bpy.ops.object.select_all(action='DESELECT')
for o in pecas: o.select_set(True)
bpy.context.view_layer.objects.active = pecas[0]
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.ops.object.join(); corpo = bpy.context.object; corpo.name = 'Esqueleto_corpo'
for pl in corpo.data.polygons: pl.use_smooth = True
corpo.parent = arm; md = corpo.modifiers.new('Armature', 'ARMATURE'); md.object = arm
print('faces', len(corpo.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath=saida)
print('ok esqueleto')
