# Filhote de lobo modelado do ZERO no Blender (Igor, 17/12/2026: "modela o lobo do zero, não pega o Vorgath").
# Filhote de ~2 meses: corpo redondo, cabeça grande, focinho curto, orelhas grandes, patas curtas e grossas,
# cauda curta e fofa, pelo cinza com barriga, peito e focinho claros, olhos amarelos.
# Malha feita com Skin + Subdivisão (corpo orgânico de uma peça só), esqueleto gerado da própria malha.
# Frente em -y (igual ao Ren). Uso: python3 modela_filhote.py <saida.blend>
import bpy, bmesh, sys, math, mathutils, random
V = mathutils.Vector; saida = sys.argv[-1]; random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
# ---------- 1) o "arame" do corpo: pontos e raios (m)
N = {}
def Z(z): return .018 + (z - .018) * .82          # patas mais curtas: achata a altura (filhote)
def p(nome, x, y, z, r, rx=None): N[nome] = (V((x, y, Z(z))), r, rx or r)
p('pelve', 0, .1, .2, .08, .09); p('barriga', 0, 0, .195, .095, .102); p('peito', 0, -.1, .21, .092, .096)
p('pescoco', 0, -.165, .255, .066); p('cabeca', 0, -.215, .3, .088, .096); p('testa', 0, -.258, .31, .072, .077)
p('focinho', 0, -.3, .288, .038, .042); p('nariz', 0, -.338, .28, .022, .025)
p('cauda1', 0, .17, .22, .04); p('cauda2', 0, .215, .195, .05); p('cauda3', 0, .25, .155, .046); p('cauda4', 0, .265, .11, .022)
for s, k in (('L', 1), ('R', -1)):
    p(f'ombro.{s}', .05*k, -.1, .175, .05); p(f'cotovelo.{s}', .055*k, -.105, .1, .038); p(f'pulso.{s}', .055*k, -.11, .048, .033)
    p(f'pata.{s}', .055*k, -.12, .02, .034); p(f'dedos.{s}', .055*k, -.145, .017, .031)
    p(f'quadril.{s}', .055*k, .105, .17, .06); p(f'joelho.{s}', .06*k, .07, .11, .045); p(f'jarrete.{s}', .06*k, .115, .06, .032)
    p(f'patat.{s}', .06*k, .1, .02, .034); p(f'dedost.{s}', .06*k, .075, .017, .031)
A = [('pelve', 'barriga'), ('barriga', 'peito'), ('peito', 'pescoco'), ('pescoco', 'cabeca'), ('cabeca', 'testa'), ('testa', 'focinho'),
     ('focinho', 'nariz'), ('pelve', 'cauda1'), ('cauda1', 'cauda2'), ('cauda2', 'cauda3'), ('cauda3', 'cauda4')]
for s in 'LR':
    A += [('peito', f'ombro.{s}'), (f'ombro.{s}', f'cotovelo.{s}'), (f'cotovelo.{s}', f'pulso.{s}'), (f'pulso.{s}', f'pata.{s}'), (f'pata.{s}', f'dedos.{s}'),
          ('pelve', f'quadril.{s}'), (f'quadril.{s}', f'joelho.{s}'), (f'joelho.{s}', f'jarrete.{s}'), (f'jarrete.{s}', f'patat.{s}'), (f'patat.{s}', f'dedost.{s}')]
nomes = list(N); idx = {n: i for i, n in enumerate(nomes)}
me = bpy.data.meshes.new('Filhote_corpo'); me.from_pydata([N[n][0] for n in nomes], [(idx[a], idx[b]) for a, b in A], [])
corpo = bpy.data.objects.new('Filhote_corpo', me); bpy.context.scene.collection.objects.link(corpo)
sk = corpo.modifiers.new('skin', 'SKIN'); sk.branch_smoothing = 0.6; sk.use_smooth_shade = True
for i, n in enumerate(nomes):
    sv = me.skin_vertices[0].data[i]; _, r, rx = N[n]; sv.radius = (rx, r)
me.skin_vertices[0].data[idx['pelve']].use_root = True
corpo.modifiers.new('sub', 'SUBSURF').levels = 2
bpy.context.view_layer.objects.active = corpo; corpo.select_set(True)
bpy.ops.object.skin_armature_create(modifier='skin')      # esqueleto gerado do arame, com pesos
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; arm.name = 'Filhote'
# nomes dos ossos legíveis (um osso por aresta, nomeado pelo ponto da ponta)
for b in arm.data.bones:
    t = b.tail_local; perto = min(nomes, key=lambda n: (N[n][0] - t).length); b.name = 'o_' + perto
bpy.context.view_layer.objects.active = corpo
for m in ('skin', 'sub'): bpy.ops.object.modifier_apply(modifier=m)
# ---------- 2) pelo: tufos pequenos (relevo) e formas do rosto
bm = bmesh.new(); bm.from_mesh(me); bm.normal_update()
tex = bpy.data.textures.new('tufos', 'CLOUDS'); tex.noise_scale = 0.012
for v in bm.verts:
    c = v.co
    # bochechas fofas e testa larga
    dc = (c - V((0, -.23, Z(.27))))
    if dc.length < .08 and abs(c.x) > .03 and c.z < Z(.3): v.co.x *= 1.0 + 0.16 * (1 - dc.length / .08)
    # focinho mais baixo na ponta (boca), queixo
    if c.y < -.28 and c.z < Z(.28): v.co.z += (c.z - Z(.28)) * 0.4
    # peito e pescoço com juba de filhote
    if -.19 < c.y < -.08 and c.z < Z(.23): v.co += v.normal * .008
bm.to_mesh(me); bm.free()
dp = corpo.modifiers.new('tufos', 'DISPLACE'); dp.texture = tex; dp.strength = .012; dp.mid_level = .5
bpy.ops.object.modifier_apply(modifier='tufos')
for pl in me.polygons: pl.use_smooth = True
# ---------- 3) orelhas, olhos e nariz (peças presas ao osso da cabeça)
def pedaco(obj, osso):
    vg = obj.vertex_groups.new(name=osso); vg.add([v.index for v in obj.data.vertices], 1.0, 'REPLACE'); return obj
osso_cab = [b.name for b in arm.data.bones if b.name in ('o_testa', 'o_cabeca')][0]
extras = []
for k in (1, -1):
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=.046, depth=.1, location=(.048 * k, -.205, Z(.4)))
    o = bpy.context.object; o.scale = (1, .42, 1); o.rotation_euler = (math.radians(-10), math.radians(20 * k), 0)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    o.modifiers.new('s', 'SUBSURF').levels = 2; bpy.ops.object.modifier_apply(modifier='s'); extras.append(pedaco(o, osso_cab))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=.0145, location=(.038 * k, -.312, Z(.318)))
    e = bpy.context.object; e.scale = (1, .75, 1); extras.append(pedaco(e, osso_cab)); e['parte'] = 'olho'
bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=.017, location=(0, -.356, Z(.281))); n = bpy.context.object; n.scale = (1.2, .8, .85)
extras.append(pedaco(n, osso_cab)); n['parte'] = 'nariz'
# ---------- 4) cor do pelo por vértice (exporta no .glb): costas cinza-escuro, flancos cinza, barriga/peito/focinho claros
def cor_pelo(c, nrm):
    # filhote de lobo cinzento: costas cinza-escuro amarronzado, flancos cinza-acastanhado, barriga, peito e focinho creme,
    # máscara escura em volta dos olhos e no alto da cabeça
    creme, flanco, costas = V((.72, .67, .58)), V((.3, .27, .23)), V((.08, .075, .07))
    t = max(0.0, min(1.0, (nrm.z + 0.05) / 0.8))
    base = flanco.lerp(costas, t)
    barriga = max(0.0, min(1.0, (-nrm.z - 0.05) / 0.5))
    focinho = 1.0 if (c.y < -.285 and c.z < Z(.292)) else 0.0
    bochecha = 1.0 if (c.y < -.2 and c.z < Z(.29) and abs(c.x) > .03) else 0.0
    peito = max(0.0, min(1.0, (-c.y - .12) / .05)) * (1.0 if c.z < Z(.25) and nrm.y < -.2 else 0)
    k = max(barriga, focinho * 0.85, bochecha * 0.7, peito * 0.85)
    if c.z < .04: k = max(k, 0.45)
    col = base.lerp(creme, k)
    olhos = (c - V((.038 if c.x > 0 else -.038, -.305, Z(.322)))).length
    if olhos < .028: col = col.lerp(costas, 0.7 * (1 - olhos / .028))
    j = random.uniform(-.025, .025); return (max(0, col.x + j), max(0, col.y + j), max(0, col.z + j), 1)
def pinta(obj, f):
    ca = obj.data.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER'); obj.data.vertices.foreach_get
    for pl in obj.data.polygons:
        for li in pl.loop_indices:
            vi = obj.data.loops[li].vertex_index; ca.data[li].color = f(obj.data.vertices[vi].co, obj.data.vertices[vi].normal)
pinta(corpo, cor_pelo)
for o in extras:
    if o.get('parte') == 'olho':
        def fo(c, nrm, o=o):
            ctr = sum((v.co for v in o.data.vertices), V()) / len(o.data.vertices); d = (c - ctr).normalized()
            front = -d.y
            if front > .86: return (.02, .02, .02, 1)         # pupila
            if front > .55: return (.85, .58, .08, 1)          # íris amarela
            return (.12, .1, .08, 1)
        pinta(o, fo)
    elif o.get('parte') == 'nariz': pinta(o, lambda c, n: (.03, .03, .03, 1))
    else:
        def fe(c, nrm):   # orelha: borda escura, dentro claro rosado
            return (.55, .44, .4, 1) if nrm.y < -.45 else (.09, .085, .08, 1)
        pinta(o, fe)
bpy.ops.object.select_all(action='DESELECT')
for o in extras: o.select_set(True)
corpo.select_set(True); bpy.context.view_layer.objects.active = corpo; bpy.ops.object.join()
# material: cor por vértice, pelo fosco; olhos e nariz brilham um pouco pelo verniz
m = bpy.data.materials.new('pelo_filhote'); nt = m.node_tree; bs = nt.nodes['Principled BSDF']
ca = nt.nodes.new('ShaderNodeAttribute'); ca.attribute_name = 'Col'; nt.links.new(ca.outputs['Color'], bs.inputs['Base Color'])
bs.inputs['Roughness'].default_value = 0.9
corpo.data.materials.clear(); corpo.data.materials.append(m)
if not any(md.type == 'ARMATURE' for md in corpo.modifiers):
    md = corpo.modifiers.new('Armature', 'ARMATURE'); md.object = arm
corpo.parent = arm
print('faces', len(corpo.data.polygons), 'ossos', len(arm.data.bones), sorted(b.name for b in arm.data.bones))
bpy.ops.wm.save_as_mainfile(filepath=saida)
print('ok filhote')
