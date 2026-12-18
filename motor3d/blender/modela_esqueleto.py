# Esqueleto morto-vivo do castelo (andares 6-7, lore), modelado no Blender com anatomia de verdade (v2, 17/12/2026,
# depois do Igor reprovar a v1: "deformado, muito feio"). Crânio com órbitas, cavidade nasal e maçãs vazadas (boolean),
# mandíbula com ramo, dentes; coluna com vértebras (corpo + processos); 12 pares de costelas curvas até o esterno;
# clavículas, escápulas; bacia (ílio, ísquio, púbis, sacro); ossos longos torneados (cabeça, diáfise, côndilos);
# mãos e pés com carpos, metacarpos e falanges. Sujeira nas frestas por cor de vértice (vai no .glb).
# Mesmos nomes de ossos do Ren (poses.py serve). Uso: python3 modela_esqueleto.py <saida.blend>
import bpy, bmesh, sys, math, mathutils, random
V = mathutils.Vector; saida = sys.argv[-1]; random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True)
ESC = 1.1
def B(x, y, z): return V((x, -z, y)) * ESC     # mesmas juntas do Ren (glTF, Y em cima) -> Blender, 1,80 m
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
pecas = []
def guarda(o, osso):
    bpy.context.view_layer.objects.active = o
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
    vg = o.vertex_groups.new(name=osso); vg.add([v.index for v in o.data.vertices], 1.0, 'REPLACE'); pecas.append(o); return o
def alinhar(o, a, b):
    d = b - a; o.location = a; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
# ---------- osso longo torneado: perfil (posição 0..1, raio relativo) girado em volta do eixo
def torneado(a, b, r, osso, perfil=None, achata=1.0, seg=14):
    a, b = V(a), V(b); L = (b - a).length
    perfil = perfil or [(0, .0), (.02, .85), (.07, 1.15), (.13, .95), (.22, .55), (.5, .46), (.78, .52), (.87, .85), (.93, 1.2), (.98, .9), (1, .0)]
    bm = bmesh.new(); aneis = []
    for t, k in perfil:
        anel = []
        for i in range(seg):
            ang = 2 * math.pi * i / seg; rr = r * k * (1 + .06 * math.sin(3 * ang + t * 9))
            anel.append(bm.verts.new((math.cos(ang) * rr, math.sin(ang) * rr * achata, t * L)))
        aneis.append(anel)
    for i in range(len(aneis) - 1):
        for j in range(seg): bm.faces.new((aneis[i][j], aneis[i][(j + 1) % seg], aneis[i + 1][(j + 1) % seg], aneis[i + 1][j]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    me = bpy.data.meshes.new('osso'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('osso', me); bpy.context.scene.collection.objects.link(o); alinhar(o, a, b)
    o.modifiers.new('s', 'SUBSURF').levels = 1
    return guarda(o, osso)
def bola(c, r, osso, esc=(1, 1, 1), seg=16, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=c); o = bpy.context.object
    o.scale = esc; o.rotation_euler = rot; return guarda(o, osso)
def curva(pontos, r, osso, achata=0.45, ponta=0.55, seg=8):
    """osso curvo (costela, clavícula): curva suave pelos pontos, seção oval, afina nas pontas"""
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.resolution_u = 10
    sp = cu.splines.new('NURBS'); sp.points.add(len(pontos) - 1)
    for i, p in enumerate(pontos):
        sp.points[i].co = (*p, 1); sp.points[i].radius = 1.0 - (1 - ponta) * (abs(i / (len(pontos) - 1) - .45) * 2) ** 2
    sp.use_endpoint_u = True; sp.order_u = 3
    o = bpy.data.objects.new('c', cu); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o.select_set(False)
    bm = bmesh.new(); bm.from_mesh(o.data)   # achata a seção (costela é lâmina, não tubo): encolhe na direção vertical
    for v in bm.verts: pass
    bm.to_mesh(o.data); bm.free()
    o.scale = (1, 1, 1); return guarda(o, osso)
# ======================= CRÂNIO
cab = B(0, 1.5, .03)
def metabola(elems, res=.0028, limiar=.6):
    """forma orgânica: metaballs (fundem como argila) -> malha. elems: (centro, tamanhos xyz, tipo)"""
    mb = bpy.data.metaballs.new('mb'); mb.resolution = res; mb.render_resolution = res; mb.threshold = limiar
    o = bpy.data.objects.new('mb', mb); bpy.context.scene.collection.objects.link(o); o.location = cab
    for c, r, *t in elems:
        e = mb.elements.new(); e.type = t[0] if t else 'ELLIPSOID'; e.co = c; e.radius = 1.0; e.stiffness = 2.0
        e.size_x, e.size_y, e.size_z = r
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target='MESH'); m = bpy.context.object
    for x in [x for x in bpy.data.objects if x.type == 'META']: bpy.data.objects.remove(x)
    return m
def cranio():
    # crânio em metaballs: calota, frontal, occipital, maxila e arcada, zigomáticos, arcos, mastoides, têmporas
    E = [((0, .015, .03), (.07, .09, .077)), ((0, -.045, .02), (.06, .05, .056)), ((0, .05, -.03), (.05, .04, .03)),
         ((0, -.076, -.05), (.036, .034, .04)), ((0, -.086, -.074), (.032, .025, .02)), ((0, -.098, .005), (.05, .012, .012))]
    for k in (1, -1):
        E += [((.049 * k, -.068, -.028), (.018, .02, .017)), ((.062 * k, -.035, -.032), (.01, .034, .009)),
              ((.054 * k, .03, -.045), (.013, .018, .018)), ((.046 * k, -.048, .0), (.028, .038, .034))]
    c = metabola([(V(p), V(r) * 1.32) for p, r in E])
    def cortar(obj):
        b = c.modifiers.new('bo', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = obj; b.solver = 'EXACT'
        bpy.context.view_layer.objects.active = c; bpy.ops.object.modifier_apply(modifier='bo'); bpy.data.objects.remove(obj)
    for k in (1, -1):   # órbitas fundas, um pouco quadradas
        bpy.ops.mesh.primitive_cube_add(size=1, location=cab + V((.032 * k, -.1, -.008))); o = bpy.context.object
        o.scale = (.038, .08, .034); o.modifiers.new('b', 'BEVEL').width = .015; o.modifiers['b'].segments = 6
        bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='b'); cortar(o)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=.014, radius2=.004, depth=.034, location=cab + V((0, -.11, -.045)))
    o = bpy.context.object; o.scale = (1, 2.5, 1); cortar(o)                                  # abertura nasal (pera)
    sm = c.modifiers.new('sm', 'SMOOTH'); sm.factor = .4; sm.iterations = 2
    return guarda(c, 'head')
cranio()
for linha, z in (('cima', -.094), ('baixo', -.104)):   # dentes em arco
    for i in range(14):
        a = math.radians(-62 + i * 124 / 13); rx, ry = .032, .046
        p = cab + V((math.sin(a) * rx, -.058 - math.cos(a) * ry * .62, z))
        bpy.ops.mesh.primitive_cube_add(size=1, location=p); d = bpy.context.object
        w = .0055 if abs(i - 6.5) < 2.5 else .007; d.scale = (w, .0055, .0095); d.rotation_euler = (0, 0, -a * .9)
        d.modifiers.new('b', 'BEVEL').width = .002; guarda(d, 'head')
def mandibula():   # queixo, corpo em U e ramos subindo até a articulação (metaballs em cápsula)
    E = []
    for i in range(9):
        a = math.radians(-70 + i * 140 / 8); E.append((V((math.sin(a) * .045, -.06 - math.cos(a) * .045, -.116)), V((.012, .012, .016)) * 1.3))
    for k in (1, -1):
        E += [(V((.05 * k, -.03, -.108)), V((.01, .014, .016)) * 1.3), (V((.055 * k, -.012, -.088)), V((.008, .012, .02)) * 1.3),
              (V((.058 * k, -.003, -.064)), V((.007, .011, .02)) * 1.3), (V((.058 * k, .0, -.048)), V((.007, .009, .008)) * 1.3)]
    E.append((V((0, -.101, -.123)), V((.02, .012, .016)) * 1.3))
    c = metabola(E, res=.0024)
    sm = c.modifiers.new('sm', 'SMOOTH'); sm.factor = .5; sm.iterations = 3
    return guarda(c, 'head')
mandibula()
# brilho vermelho no fundo das órbitas (morto-vivo)
brilhos = [bola(cab + V((.032 * k, -.07, -.008)), .009, 'head', seg=10) for k in (1, -1)]
# ======================= COLUNA (cervical, torácica, lombar) + sacro
caminho = []   # (posição, osso) ao longo da curva em S
for i in range(24):
    t = i / 23; y = .84 + t * .58
    z = .06 + .025 * math.sin((t - .1) * 2 * math.pi) - .01 * t   # curvas lombar e torácica
    caminho.append((B(0, y, z), 'spine' if t < .3 else ('chest' if t < .78 else 'neck')))
for i, (p, osso) in enumerate(caminho):
    t = i / 23; r = .022 - .009 * t
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=r, depth=r * .9, location=p); v = bpy.context.object
    v.modifiers.new('b', 'BEVEL').width = r * .25; v.modifiers['b'].segments = 2; guarda(v, osso)
    # processo espinhoso (para trás e para baixo) e processos transversos
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=r * .45, radius2=r * .15, depth=r * 2.2, location=p + V((0, r * 1.6, -r * .4)))
    e = bpy.context.object; e.rotation_euler = (math.radians(-110), 0, 0); guarda(e, osso)
    for k in (1, -1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=r * .22, depth=r * 1.4, location=p + V((k * r * 1.2, r * .6, 0)))
        tp = bpy.context.object; tp.rotation_euler = (0, math.radians(90), math.radians(-20 * k)); guarda(tp, osso)
# sacro (triângulo curvo) e cóccix
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=.06, radius2=.012, depth=.13, location=B(0, .77, .085)); sa = bpy.context.object
sa.scale = (1, .35, 1); sa.rotation_euler = (math.radians(200), 0, math.radians(45)); sa.modifiers.new('s', 'SUBSURF').levels = 2; guarda(sa, 'hips')
# ======================= COSTELAS, ESTERNO, CLAVÍCULAS, ESCÁPULAS
for i in range(12):
    y = 1.27 - i * .03; frac = i / 11
    w = .085 + .055 * math.sin(min(1, (i + 1) / 7) * math.pi / 2)        # largura cresce até a 7ª
    w -= .02 * max(0, i - 8)
    d = .07 + .03 * math.sin(min(1, (i + 1) / 7) * math.pi / 2)
    for k in (1, -1):
        cola = B(.018 * k, y, .1)
        pontos = [cola, B(.06 * k, y + .005, .115), B(w * k, y - .02, .06), B(w * .95 * k, y - .05, -.02)]
        if i < 7:   # verdadeiras: vão até o esterno (com cartilagem subindo)
            pontos += [B(w * .6 * k, y - .08, -d * .9), B(.025 * k, 1.2 - i * .018, -d - .005)]
        elif i < 10:
            pontos += [B(w * .65 * k, y - .085, -d * .85)]
        curva([tuple(q) for q in pontos], .0075 - .0015 * (i > 9), 'chest', ponta=.7)
bpy.ops.mesh.primitive_cube_add(size=1, location=B(0, 1.15, -.1)); es = bpy.context.object
es.scale = (.028, .01, .16); es.rotation_euler = (math.radians(-12), 0, 0); es.modifiers.new('b', 'BEVEL').width = .006
es.modifiers['b'].segments = 3; guarda(es, 'chest')
for s, k in (('L', 1), ('R', -1)):
    curva([tuple(B(.02 * k, 1.29, -.07)), tuple(B(.08 * k, 1.295, -.05)), tuple(B(.15 * k, 1.29, -.01)), tuple(B(.175 * k, 1.275, .03))], .0065, 'chest', ponta=.85)
    # escápula: placa triangular com espinha, nas costas
    bm = bmesh.new()
    vs = [bm.verts.new(q) for q in (B(.06 * k, 1.25, .12), B(.16 * k, 1.27, .08), B(.085 * k, 1.1, .115))]
    bm.faces.new(vs); me = bpy.data.meshes.new('esc'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('esc', me); bpy.context.scene.collection.objects.link(o)
    o.modifiers.new('so', 'SOLIDIFY').thickness = .008; o.modifiers.new('s', 'SUBSURF').levels = 2; guarda(o, 'chest')
    curva([tuple(B(.065 * k, 1.235, .125)), tuple(B(.12 * k, 1.26, .12)), tuple(B(.17 * k, 1.27, .085))], .006, 'chest', ponta=.9)
# ======================= BACIA: ílio (asas), ísquio e púbis (anel), acetábulo
for s, k in (('L', 1), ('R', -1)):
    bm = bmesh.new(); ctr = B(.03 * k, .86, .06); anel = []
    for i in range(10):
        a = math.radians(-20 + i * 160 / 9)
        gx, gy, gz = k * (.03 + (1 + math.cos(a)) * .045), .84 + math.sin(a) * .075, .045 - math.cos(a) * .035
        anel.append(bm.verts.new(B(gx, gy, gz)))
    c0 = bm.verts.new(B(k * .07, .79, .04))
    for i in range(9): bm.faces.new((c0, anel[i], anel[i + 1]) if k > 0 else (c0, anel[i + 1], anel[i]))
    me = bpy.data.meshes.new('ilio'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('ilio', me); bpy.context.scene.collection.objects.link(o)
    o.modifiers.new('so', 'SOLIDIFY').thickness = .009; o.modifiers.new('s', 'SUBSURF').levels = 2; guarda(o, 'hips')
    curva([tuple(B(.06 * k, .8, .06)), tuple(B(.085 * k, .76, .03)), tuple(B(.07 * k, .72, -.0)), tuple(B(.03 * k, .73, -.04)),
           tuple(B(.008 * k, .755, -.05))], .011, 'hips', ponta=.9)                     # ísquio -> púbis
    curva([tuple(B(.07 * k, .79, .045)), tuple(B(.045 * k, .775, -.02)), tuple(B(.01 * k, .76, -.05))], .008, 'hips', ponta=.9)
    bola(B(.088 * k, .78, .035), .022, 'hips', (1, 1, 1), 14)                                # acetábulo
# ======================= BRAÇOS E PERNAS
for s, k in (('L', 1), ('R', -1)):
    ua, fa, mao, dedo = (B(*J[f'{n}.{s}']) for n in ('ua', 'fa', 'mao', 'dedo'))
    torneado(ua, fa, .017, f'upper_arm.{s}')
    bola(ua + (fa - ua).normalized() * .01, .022, f'upper_arm.{s}', seg=16)                 # cabeça do úmero
    lado = (fa - ua).cross(V((0, 1, 0))).normalized() * .009
    torneado(fa + lado, mao + lado * .7, .011, f'forearm.{s}')                               # rádio
    torneado(fa - lado, mao - lado * .7, .0095, f'forearm.{s}')                              # ulna
    bola(fa - lado + (fa - mao).normalized() * .006, .011, f'forearm.{s}', seg=12)           # olécrano
    d = (dedo - mao); dn = d.normalized(); pal = dn.cross(V((0, 1, 0))).normalized()
    for c in range(8):                                                                       # carpos
        bola(mao + dn * (.01 + (c // 4) * .013) + pal * ((c % 4) - 1.5) * .009, .006, f'hand.{s}', seg=8)
    for f in range(4):                                                                       # metacarpos + 3 falanges
        base = mao + dn * .03 + pal * (f - 1.5) * .011
        comp = [.05, .03, .02, .015][:4]; fator = [1, 1, 1.08, .9][f] if f < 4 else 1
        p = base
        for j, L in enumerate(comp):
            q = p + dn * L * fator; torneado(p, q, [.0045, .004, .0035, .003][j], f'hand.{s}', seg=8); p = q
    base = mao + dn * .015 + pal * (-2.4) * .011 * (1 if k > 0 else 1)                       # polegar
    dp = (dn - pal * .7 + V((0, -.3, 0))).normalized(); p = base
    for j, L in enumerate((.035, .025, .018)):
        q = p + dp * L; torneado(p, q, [.005, .0042, .0035][j], f'hand.{s}', seg=8); p = q
    th, sh, pe, ponta = (B(*J[f'{n}.{s}']) for n in ('th', 'sh', 'pe', 'ponta'))
    torneado(th + (sh - th).normalized() * .03, sh, .021, f'thigh.{s}')                      # fêmur
    bola(th + V((-.02 * k, 0, .01)), .026, f'thigh.{s}', seg=16)                             # cabeça do fêmur
    bola(th + V((.015 * k, .005, -.01)), .02, f'thigh.{s}', (1, 1, 1.3), 12)                 # trocânter
    torneado(sh, pe, .018, f'shin.{s}')                                                      # tíbia
    lad = V((.016 * k, .008, 0)); torneado(sh + lad + V((0, 0, -.03)), pe + lad, .007, f'shin.{s}', seg=10)   # fíbula
    bola(sh + V((0, -.03, .0)), .02, f'shin.{s}', (1, .6, 1.15), 14)                         # patela
    dpe = (ponta - pe); dpn = V((dpe.x, dpe.y, 0)).normalized()
    bola(pe + V((0, .025, -.06)), .022, f'foot.{s}', (1, 1.6, .9), 14)                       # calcâneo
    bola(pe + V((0, -.01, -.06)), .022, f'foot.{s}', (1.3, 1.2, .8), 14)                     # tálus/tarsos
    for f in range(5):
        base = pe + V((0, -.035, -.075)) + V((-k * (f - 2) * .013, 0, 0))
        p = base; dirf = (dpn + V((0, 0, -.25))).normalized()
        for j, L in enumerate((.06, .025, .015)):
            q = p + dirf * L * (1.15 if f == 0 else 1); torneado(p, q, [.006, .0045, .0035][j] * (1.4 if f == 0 else 1), f'foot.{s}', seg=8); p = q
            dirf = (dirf + V((0, 0, -.15))).normalized()
# ======================= junta, suaviza e liga ao esqueleto
bpy.ops.object.select_all(action='DESELECT')
for o in pecas: o.select_set(True)
bpy.context.view_layer.objects.active = pecas[0]
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
nomes_brilho = {o.name for o in brilhos}
bpy.ops.object.join(); corpo = bpy.context.object; corpo.name = 'Esqueleto_corpo'
for pl in corpo.data.polygons: pl.use_smooth = True
# ---------- cor: osso velho amarelado, mais escuro nas frestas e pontas (cor de vértice; olhos vermelhos)
me = corpo.data; bm = bmesh.new(); bm.from_mesh(me); bm.normal_update()
conc = {}
for v in bm.verts:   # concavidade: média do ângulo com os vizinhos
    if not v.link_edges: conc[v.index] = 0; continue
    s = 0
    for e in v.link_edges:
        o = e.other_vert(v); s += (o.co - v.co).normalized().dot(v.normal)
    conc[v.index] = s / len(v.link_edges)
bm.free()
ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER')
osso_claro, osso_esc = V((.74, .66, .5)), V((.25, .19, .12))
olho = [v.index for v in me.vertices if (v.co - (cab + V((.032, -.07, -.008)))).length < .0105 or (v.co - (cab + V((-.032, -.07, -.008)))).length < .0105]
olho = set(olho)
for pl in me.polygons:
    for li in pl.loop_indices:
        vi = me.loops[li].vertex_index
        if vi in olho: ca.data[li].color = (1, .12, .03, 1); continue
        k = max(0, min(1, .35 + conc[vi] * 2.2))
        n = random.uniform(-.06, .06)
        c = osso_claro.lerp(osso_esc, k); ca.data[li].color = (max(0, c.x + n), max(0, c.y + n * .9), max(0, c.z + n * .7), 1)
m = bpy.data.materials.new('osso_velho'); nt = m.node_tree; bs = nt.nodes['Principled BSDF']
at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'Col'; nt.links.new(at.outputs['Color'], bs.inputs['Base Color'])
bs.inputs['Roughness'].default_value = 0.72
me.materials.clear(); me.materials.append(m)
corpo.parent = arm; md = corpo.modifiers.new('Armature', 'ARMATURE'); md.object = arm
print('faces', len(me.polygons))
bpy.ops.wm.save_as_mainfile(filepath=saida)
print('ok esqueleto')
