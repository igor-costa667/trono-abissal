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
bpy.context.view_layer.objects.active = me; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0004); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
mn2, mx2 = caixa([me]); tam2 = mx2 - mn2
# 3) juntas achadas no próprio corpo: patas (fatias baixas), ombro/quadril, coluna, cabeça (focinho = ponta da frente), cauda
import numpy as np
co = np.array([v.co[:] for v in me.data.vertices]); H = co[:, 2].max(); X0, X1 = co[:, 0].min(), co[:, 0].max()
def fatia(z, sel):
    m = co[(np.abs(co[:, 2] - z) < .03 * H) & sel]; return m
pernas = {}
baixo = co[co[:, 2] < .12 * H]; cx = np.median(baixo[:, 0])
for frente_, nome_ in ((True, '0'), (False, '1')):
    for lado, ln in ((1, 'Left'), (-1, 'Right')):
        sel = ((co[:, 0] > cx) == frente_) & (co[:, 1] * lado > 0)
        pts = []
        for z in (.06, .22, .4, .58):
            m = fatia(z * H, sel)
            if frente_: m = m[m[:, 0] > cx] if len(m) else m
            pts.append(V((np.median(m[:, 0]), np.median(m[:, 1]), z * H)) if len(m) else V((cx, .05 * lado, z * H)))
        pernas[(nome_, ln)] = pts
ombro_x = np.mean([pernas[('0', l)][3].x for l in ('Left', 'Right')]); quadril_x = np.mean([pernas[('1', l)][3].x for l in ('Left', 'Right')])
tronco_z = .66 * H
frente_pts = co[co[:, 0] > X1 - .12 * (X1 - X0)]; nariz = V(frente_pts[np.argmax(frente_pts[:, 0])])
cab_c = V((X1 - .16 * (X1 - X0), 0, np.median(co[co[:, 0] > ombro_x + .08 * (X1 - X0)][:, 2])))
tras = co[co[:, 0] < X0 + .1 * (X1 - X0)]; cauda_p = V(tras[np.argmin(tras[:, 0])])
PERNA_X = None
J = {}
raiz = V((quadril_x, 0, tronco_z))
arm = bpy.data.objects.new('Lobo', bpy.data.armatures.new('Lobo_ossos')); bpy.context.scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); E = arm.data.edit_bones
def osso(n, h, t, pai=None):
    b = E.new(n); b.head = h; b.tail = t if (t - h).length > 1e-4 else h + V((0, 0, .01)); 
    if pai: b.parent = E[pai]
    return b
osso('tripo::Root', V((quadril_x, 0, .1 * H)), raiz)
m1 = raiz.lerp(V((ombro_x, 0, tronco_z + .03 * H)), .5); om = V((ombro_x, 0, tronco_z + .04 * H))
osso('tripo::Spine_0', raiz, m1, 'tripo::Root'); osso('tripo::Spine_1', m1, om, 'tripo::Spine_0')
pesc = V((ombro_x + .1 * (X1 - X0), 0, tronco_z + .14 * H)); osso('tripo::Spine_2', om, pesc, 'tripo::Spine_1')
osso('tripo::Head_0', pesc, cab_c.lerp(pesc, .5), 'tripo::Spine_2'); osso('bone_15', cab_c.lerp(pesc, .5), cab_c, 'tripo::Head_0')
osso('bone_16', cab_c, cab_c.lerp(nariz, .55), 'bone_15'); osso('bone_17', cab_c.lerp(nariz, .55), cab_c.lerp(nariz, .85), 'bone_16')
osso('bone_18', cab_c.lerp(nariz, .85), nariz, 'bone_17')
boca = cab_c.lerp(nariz, .45) + V((0, 0, -.06 * H)); osso('Mandibula', boca, nariz + V((0, 0, -.07 * H)), 'bone_16')
# cauda: base no alto da anca, atrás do quadril; ponta = ponto mais baixo no meio (|y| pequeno) atrás das patas traseiras
traseira = co[(co[:, 0] < quadril_x - .02 * (X1 - X0)) & (np.abs(co[:, 1]) < .035 * H) & (co[:, 2] > .08 * H)]
alto = traseira[traseira[:, 2] > .55 * H]
rabo0 = V((alto[:, 0].min() + .03 * (X1 - X0), 0, np.percentile(alto[:, 2], 70))) if len(alto) else V((X0 + .1 * (X1 - X0), 0, tronco_z))
cand = traseira[traseira[:, 0] < rabo0.x + .02 * (X1 - X0)]
ponta_c = V(cand[np.argmin(cand[:, 2])]) if len(cand) else cauda_p
meio_c = rabo0.lerp(ponta_c, .5) + V((-.04 * (X1 - X0), 0, 0))   # curva para trás antes de cair
osso('bone_19', raiz, rabo0, 'tripo::Root'); osso('bone_20', rabo0, rabo0.lerp(meio_c, .4), 'bone_19')
pts_c = [rabo0.lerp(meio_c, .4), meio_c, meio_c.lerp(ponta_c, .45), meio_c.lerp(ponta_c, .75), ponta_c]
prev = 'bone_20'
for i in range(4): osso(f'tripo::Tail_{i}', pts_c[i], pts_c[i + 1], prev); prev = f'tripo::Tail_{i}'
print('cauda', tuple(round(c, 2) for c in rabo0), tuple(round(c, 2) for c in ponta_c))
for (nm, ln), pts in pernas.items():
    topo = V((pts[3].x, pts[3].y * .8, tronco_z)); p40, p22, p06 = pts[2], pts[1], pts[0]
    if nm == '0':
        pai = 'tripo::Spine_1'
        cl = osso('bone_9' if ln == 'Right' else 'tripo::Spine_3', om, topo, pai); pai = cl.name
    else: pai = 'tripo::Root'
    ponta = p06 + V(((.06 if nm == '0' else .05) * (X1 - X0) * .5, 0, -.05 * H))
    osso(f'tripo::{nm}_{ln}_Limb_0', topo, p40, pai); osso(f'tripo::{nm}_{ln}_Limb_1', p40, p22, f'tripo::{nm}_{ln}_Limb_0')
    osso(f'tripo::{nm}_{ln}_Limb_2', p22, p06, f'tripo::{nm}_{ln}_Limb_1'); osso(f'tripo::{nm}_{ln}_Limb_3', p06, ponta, f'tripo::{nm}_{ln}_Limb_2')
bpy.ops.object.mode_set(mode='OBJECT')
print('pernas', {f'{k[0]}{k[1][0]}': tuple(round(c, 2) for c in v[0]) for k, v in pernas.items()}, 'nariz', tuple(round(c, 2) for c in nariz))
bpy.ops.object.select_all(action='DESELECT'); me.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
try: bpy.ops.object.parent_set(type='ARMATURE_AUTO')
except Exception as e: print('pesos automáticos falharam:', e); bpy.ops.object.parent_set(type='ARMATURE_ENVELOPE')
bpy.ops.object.select_all(action='DESELECT'); me.select_set(True); bpy.context.view_layer.objects.active = me
bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
bpy.ops.object.vertex_group_smooth(group_select_mode='ALL', factor=0.6, repeat=6, expand=0.1)
bpy.ops.object.mode_set(mode='OBJECT')
# cabeça firme: focinho (bone_17, bone_18) vai junto do osso da cabeça (bone_16); mandíbula só no queixo de baixo
G = {g.name: g for g in me.vertex_groups}; gi = {g.index: g.name for g in me.vertex_groups}
def linha_boca(x):   # da articulação da boca até embaixo do nariz
    t = max(0.0, min(1.0, (x - boca.x) / max(1e-6, nariz.x - boca.x))); return boca.z + t * ((nariz.z - .05 * H) - boca.z)
for v in me.data.vertices:
    w = {gi[g.group]: g.weight for g in v.groups}
    junta = w.pop('bone_17', 0) + w.pop('bone_18', 0)
    if junta: w['bone_16'] = w.get('bone_16', 0) + junta
    if 'Mandibula' in w and (v.co.z > linha_boca(v.co.x) or v.co.x < boca.x - .01 * (X1 - X0)):
        w['bone_16'] = w.get('bone_16', 0) + w.pop('Mandibula')
    elif v.co.x > boca.x and v.co.z < linha_boca(v.co.x) - .01 * H and v.co.z > .45 * H and v.co.x > cab_c.x:
        tot = sum(w.values()) or 1; w = {k: x * .2 / tot for k, x in w.items()}; w['Mandibula'] = w.get('Mandibula', 0) + .8
    if not w or sum(w.values()) < 1e-6: w = {'bone_16': 1.0} if v.co.x > cab_c.x - .05 * (X1 - X0) else {}
    tot = sum(w.values()) or 1
    for nome_g in list(gi.values()):
        if nome_g in w: G[nome_g].add([v.index], w[nome_g] / tot, 'REPLACE')
        elif nome_g in ('bone_17', 'bone_18', 'Mandibula', 'bone_16'): G[nome_g].remove([v.index])
# vértices que ficaram sem peso nenhum: copiam os pesos do vizinho mais perto que tem peso (no motor, sem peso = vai para a origem e rasga)
import numpy as _n
gi2 = {g.index: g.name for g in me.vertex_groups}
tem = [v for v in me.data.vertices if sum(g.weight for g in v.groups) > 1e-4]; sem_l = [v for v in me.data.vertices if sum(g.weight for g in v.groups) <= 1e-4]
if sem_l:
    P_ = _n.array([v.co[:] for v in tem])
    for v in sem_l:
        j = int(_n.argmin(((P_ - _n.array(v.co[:])) ** 2).sum(1))); fonte = tem[j]
        for g in fonte.groups: me.vertex_groups[gi2[g.group]].add([v.index], g.weight, 'REPLACE')
sem = sum(1 for v in me.data.vertices if sum(g.weight for g in v.groups) <= 1e-4); print('vertices sem osso', sem, '(consertados', len(sem_l), ') de', len(me.data.vertices))
# clarear a textura (o TRELLIS escurece) e material fosco
import numpy as _np
cl = float(opt.get('clarear', '1.0'))
for mat in me.data.materials:
    if not mat or not mat.node_tree: continue
    for nd in mat.node_tree.nodes:
        if nd.type == 'TEX_IMAGE' and nd.image and 'normal' not in nd.image.name.lower() and cl != 1.0:
            px = _np.array(nd.image.pixels[:], dtype=_np.float32).reshape(-1, 4); px[:, :3] = _np.clip(px[:, :3], 0, 1) ** (1.0 / cl)   # clareia pela curva (gama), sem estourar
            nd.image.pixels = px.ravel().tolist(); nd.image.pack()
        if nd.type == 'BSDF_PRINCIPLED':
            for inp in ('Metallic', 'Roughness'):
                for l in list(nd.inputs[inp].links): mat.node_tree.links.remove(l)
            nd.inputs['Metallic'].default_value = 0; nd.inputs['Roughness'].default_value = .85
    mat.use_backface_culling = False
# 4) volta à escala do Vorgath no motor (o motor multiplica pelo 'tamanho'): ombro 1,22 = tamanho 1
kk = 1.22 / ombro; arm.scale = (kk, kk, kk)
bpy.ops.object.select_all(action='SELECT'); bpy.context.view_layer.objects.active = arm
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.export_scene.gltf(filepath=saida, export_format='GLB', export_skins=True, export_animations=False, export_yup=True,
                          export_image_format='JPEG', export_jpeg_quality=85, export_apply=False)
bpy.ops.wm.save_as_mainfile(filepath=saida.replace('.glb', '.blend'))
print('ok lobo', saida, 'tamanho no motor =', round(ombro / 1.22, 3))
