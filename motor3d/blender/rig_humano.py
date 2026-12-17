# Monta o esqueleto de animação num humanoide gerado (TRELLIS / Hunyuan3D / Tripo), com os MESMOS ossos do Ren
# (as poses de poses.py servem). Juntas das pernas e do tronco em proporção à altura; mãos, joelhos e tornozelos achados na malha.
# Pesos por distância aos ossos (funciona em malha fina, como o esqueleto, onde os pesos automáticos falham).
# Uso: python3 rig_humano.py <modelo.glb> <saida.blend> --altura=1.8 --frente=-y --nome=Esqueleto --clarear=1.4
import bpy, sys, math, mathutils, numpy as np
V = mathutils.Vector
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
pos = [a for a in args if not a.startswith('--')]; opt = dict(a[2:].split('=') for a in args if a.startswith('--'))
entrada, saida = pos[-2], pos[-1]; H = float(opt.get('altura', 1.8)); nome = opt.get('nome', 'Humano'); frente = opt.get('frente', '-y')
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=entrada)
for o in [o for o in bpy.data.objects if o.type != 'MESH' or o.name.startswith('Icosphere')]: bpy.data.objects.remove(o)
ms = [o for o in bpy.data.objects]; bpy.ops.object.select_all(action='DESELECT')
for o in ms: o.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
if len(ms) > 1: bpy.ops.object.join()
me = bpy.context.object; me.name = f'{nome}_corpo'; me.parent = None
me.rotation_euler = (0, 0, {'-y': 0, '+y': math.pi, '+x': math.pi / 2, '-x': -math.pi / 2}[frente])
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
co = np.array([v.co[:] for v in me.data.vertices]); mn, mx = co.min(0), co.max(0)
k = H / (mx[2] - mn[2]); me.scale = (k,) * 3; me.location = (-(mn[0] + mx[0]) / 2 * k, -(mn[1] + mx[1]) / 2 * k, -mn[2] * k)
bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
co = np.array([v.co[:] for v in me.data.vertices])
f = H / 1.65   # proporções do Ren (1,65 m)
def faixa(z0, z1, lado):
    sel = co[(co[:, 2] > z0) & (co[:, 2] < z1) & (co[:, 0] * lado > 0.02)]
    return sel
def meio_perna(z, lado):
    s = faixa(z - .02, z + .02, lado); s = s[np.abs(s[:, 0]) < .25 * f]
    return V((np.median(s[:, 0]), np.median(s[:, 1]), z)) if len(s) else V((.11 * f * lado, 0, z))
J = {}
J['hips'] = V((0, 0, .80 * f)); J['spine'] = V((0, 0, .90 * f)); J['chest'] = V((0, 0, 1.08 * f)); J['neck'] = V((0, 0, 1.30 * f))
J['head'] = V((0, 0, 1.39 * f)); J['topo'] = V((0, 0, H))
for s, l in (('L', 1), ('R', -1)):
    # ponta dos dedos: o ponto mais afastado do corpo na altura das mãos
    m = faixa(.3 * H, .9 * H, l); m = m[np.abs(m[:, 0]) > .12 * f]          # serve para T-pose e A-pose
    ponta = V(m[np.argmax(np.abs(m[:, 0]))]) if len(m) else V((.42 * f * l, 0, .8 * f))
    cot = faixa(ponta.z - .06, ponta.z + .06, l)
    ua = V((.18 * f * l, 0, 1.25 * f)); dirb = (ponta - ua).normalized(); Lb = (ponta - ua).length
    J[f'ombro.{s}'] = V((.04 * f * l, 0, 1.28 * f)); J[f'ua.{s}'] = ua
    J[f'fa.{s}'] = ua + dirb * Lb * .43 + V((0, .015, 0)); J[f'mao.{s}'] = ua + dirb * Lb * .8; J[f'dedo.{s}'] = ponta
    J[f'th.{s}'] = V((.095 * f * l, 0, .80 * f)); J[f'sh.{s}'] = meio_perna(.27 * H, l); J[f'pe.{s}'] = meio_perna(.06 * H, l)
    J[f'ponta.{s}'] = J[f'pe.{s}'] + V((0, -.12 * f, -.04 * f))
ossos = {'hips': ('hips', 'spine', None), 'spine': ('spine', 'chest', 'hips'), 'chest': ('chest', 'neck', 'spine'), 'neck': ('neck', 'head', 'chest'), 'head': ('head', 'topo', 'neck')}
for s in 'LR':
    ossos |= {f'shoulder.{s}': (f'ombro.{s}', f'ua.{s}', 'chest'), f'upper_arm.{s}': (f'ua.{s}', f'fa.{s}', f'shoulder.{s}'),
              f'forearm.{s}': (f'fa.{s}', f'mao.{s}', f'upper_arm.{s}'), f'hand.{s}': (f'mao.{s}', f'dedo.{s}', f'forearm.{s}'),
              f'thigh.{s}': (f'th.{s}', f'sh.{s}', 'hips'), f'shin.{s}': (f'sh.{s}', f'pe.{s}', f'thigh.{s}'), f'foot.{s}': (f'pe.{s}', f'ponta.{s}', f'shin.{s}')}
arm = bpy.data.objects.new(nome, bpy.data.armatures.new(f'{nome}_ossos')); bpy.context.scene.collection.objects.link(arm)
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
for n, (h, t, p) in ossos.items():
    b = arm.data.edit_bones.new(n); b.head = J[h]; b.tail = J[t]
for n, (h, t, p) in ossos.items():
    if p: arm.data.edit_bones[n].parent = arm.data.edit_bones[p]; arm.data.edit_bones[n].use_connect = (h == ossos[p][1])
bpy.ops.object.mode_set(mode='OBJECT')
# pesos por distância ao segmento de cada osso (2 mais perto, queda suave); braços e pernas só pegam do próprio lado
nomes = list(ossos); A = np.array([J[ossos[n][0]][:] for n in nomes]); Bp = np.array([J[ossos[n][1]][:] for n in nomes])
AB = Bp - A; L2 = (AB ** 2).sum(1)
t = np.clip(((co[:, None, :] - A[None]) * AB[None]).sum(2) / L2[None], 0, 1)
d = np.linalg.norm(co[:, None, :] - (A[None] + t[..., None] * AB[None]), axis=2)
for i, n in enumerate(nomes):
    if n.endswith('.L'): d[co[:, 0] < -.01, i] = 9
    if n.endswith('.R'): d[co[:, 0] > .01, i] = 9
    if n == 'head': d[co[:, 2] < .78 * H, i] = 9
    # braço só pega o que está fora do tronco (senão a mão, perto do quadril, arrasta a bacia e as costelas)
    if n.split('.')[0] in ('upper_arm', 'forearm', 'hand'):
        dentro = (np.abs(co[:, 0]) < (.215 if n.startswith('upper') else .19) * f) | ((co[:, 2] < 1.2 * f) & (np.abs(co[:, 0]) < .2 * f))
        d[dentro, i] = 9
    if n.split('.')[0] == 'shoulder': d[np.abs(co[:, 0]) < .06 * f, i] = 9
    if n.split('.')[0] in ('thigh', 'shin', 'foot'): d[co[:, 2] > .86 * f, i] = 9
    if n in ('spine', 'chest', 'neck', 'hips'): d[(np.abs(co[:, 0]) > .2 * f) & (co[:, 2] < 1.22 * f) & (co[:, 2] > .55 * f), i] = 9
sig = .035 * f
w = np.exp(-(d / sig) ** 2) + 1e-9
top = np.argsort(d, 1)[:, :2]
grupos = {n: me.vertex_groups.new(name=n) for n in nomes}
for vi in range(len(co)):
    a, b = top[vi]; wa, wb = w[vi, a], w[vi, b]; s_ = wa + wb
    grupos[nomes[a]].add([vi], wa / s_, 'REPLACE')
    if wb / s_ > .05: grupos[nomes[b]].add([vi], wb / s_, 'REPLACE')
me.parent = arm; md = me.modifiers.new('Armature', 'ARMATURE'); md.object = arm
# clarear a textura (o TRELLIS escurece) e deixar o material fosco
cl = float(opt.get('clarear', 1.0))
for mat in me.data.materials:
    if not mat or not mat.node_tree: continue
    for nd in mat.node_tree.nodes:
        if nd.type == 'TEX_IMAGE' and nd.image and 'normal' not in nd.image.name.lower() and cl != 1.0:
            px = np.array(nd.image.pixels[:], dtype=np.float32).reshape(-1, 4); px[:, :3] = np.clip(px[:, :3] * cl, 0, 1)
            nd.image.pixels = px.ravel().tolist(); nd.image.pack()
        if nd.type == 'BSDF_PRINCIPLED':
            for inp in ('Metallic', 'Roughness'):
                for l in list(nd.inputs[inp].links): mat.node_tree.links.remove(l)
            nd.inputs['Metallic'].default_value = 0; nd.inputs['Roughness'].default_value = .75
print('juntas', {n: tuple(round(x, 2) for x in J[n]) for n in ('fa.L', 'mao.L', 'dedo.L', 'sh.L', 'pe.L')})
bpy.ops.wm.save_as_mainfile(filepath=saida); print('ok humano', len(co), 'vertices')
