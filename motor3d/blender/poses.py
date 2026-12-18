# Poses e animação por keyframes no Blender, sem Mixamo (Igor, 17/12/2026).
# Cada pose diz para onde cada osso aponta (no espaço do personagem: +x = esquerda dele, -y = frente, +z = cima)
# e um giro opcional no próprio eixo. A animação é uma lista de (quadro, pose) com curvas suaves entre elas.
import bpy, mathutils, math
V = mathutils.Vector
ORDEM = ['hips', 'spine', 'chest', 'neck', 'head', 'mochila', 'shoulder.L', 'upper_arm.L', 'forearm.L', 'hand.L',
         'shoulder.R', 'upper_arm.R', 'forearm.R', 'hand.R', 'thigh.L', 'shin.L', 'foot.L', 'thigh.R', 'shin.R', 'foot.R']
def espelha(pose):
    """troca L e R (x invertido) para fazer o lado de lá"""
    out = {}
    for n, v in pose.items():
        m = n.replace('.L', '.T').replace('.R', '.L').replace('.T', '.R')
        if isinstance(v, tuple) and len(v) >= 3 and not isinstance(v[0], tuple):
            out[m] = (-v[0], v[1], v[2]) + tuple(v[3:])
        else: out[m] = v
    return out
# ossos do VRoid (VRM) com os nomes das poses daqui
MAPA_VRM = {'hips': 'J_Bip_C_Hips', 'spine': 'J_Bip_C_Spine', 'chest': 'J_Bip_C_Chest', 'neck': 'J_Bip_C_Neck', 'head': 'J_Bip_C_Head'}
for _s in 'LR':
    MAPA_VRM |= {f'shoulder.{_s}': f'J_Bip_{_s}_Shoulder', f'upper_arm.{_s}': f'J_Bip_{_s}_UpperArm', f'forearm.{_s}': f'J_Bip_{_s}_LowerArm',
                 f'hand.{_s}': f'J_Bip_{_s}_Hand', f'thigh.{_s}': f'J_Bip_{_s}_UpperLeg', f'shin.{_s}': f'J_Bip_{_s}_LowerLeg', f'foot.{_s}': f'J_Bip_{_s}_Foot'}
class _Map:
    def __init__(s, P, m): s.P, s.m = P, m
    def __getitem__(s, n): return s.P[s.m.get(n, n)]
    def __contains__(s, n): return s.m.get(n, n) in s.P
    def __iter__(s): return iter(s.P)
def ossos(arm):
    P = arm.pose.bones
    return _Map(P, MAPA_VRM) if 'J_Bip_C_Hips' in P else P
# direção do membro = da articulação até a próxima (vale para qualquer esqueleto, inclusive o do VRoid)
FILHO = {'hips': 'spine', 'spine': 'chest', 'chest': 'neck', 'neck': 'head'}
for _s in 'LR':
    FILHO |= {f'shoulder.{_s}': f'upper_arm.{_s}', f'upper_arm.{_s}': f'forearm.{_s}', f'forearm.{_s}': f'hand.{_s}',
              f'thigh.{_s}': f'shin.{_s}', f'shin.{_s}': f'foot.{_s}'}
FILHO_VRM = {f'hand.{_s}': f'J_Bip_{_s}_Middle1' for _s in 'LR'} | {f'foot.{_s}': f'J_Bip_{_s}_ToeBase' for _s in 'LR'}
def dir_local(P, n, vrm):
    """direção do membro no espaço de descanso do próprio osso"""
    b = P[n].bone; M = b.matrix_local
    if vrm and n in FILHO_VRM and FILHO_VRM[n] in P.P: alvo = P.P[FILHO_VRM[n]].bone.head_local
    elif n == 'head' and vrm: alvo = b.head_local + V((0, 0, 0.2))
    elif n in FILHO and FILHO[n] in P: alvo = P[FILHO[n]].bone.head_local
    else: alvo = b.tail_local
    return (M.to_3x3().inverted() @ (alvo - b.head_local)).normalized()
def aplica(arm, pose):
    """pose: {osso: (dx, dy, dz[, giro_graus])}, e 'raiz': (x, y, z) desloca o quadril"""
    P = ossos(arm)
    for b in P: b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = (1, 0, 0, 0); b.location = (0, 0, 0)
    bpy.context.view_layer.update()
    if 'raiz' in pose: P['hips'].location = V(pose['raiz']) @ P['hips'].bone.matrix_local.to_3x3()  # mundo -> local do osso
    bpy.context.view_layer.update()
    for n in ORDEM:
        if n not in pose or n not in P: continue
        d = pose[n]; pb = P[n]
        alvo = V(d[:3]).normalized(); giro = d[3] if len(d) > 3 else 0
        M = pb.matrix.copy(); y = (M.to_3x3() @ dir_local(P, n, isinstance(P, _Map))).normalized()
        q = y.rotation_difference(alvo)
        if giro: q = mathutils.Quaternion(alvo, math.radians(giro)) @ q
        R = (q.to_matrix() @ M.to_3x3()).to_4x4(); R.translation = M.translation
        pb.matrix = R
        bpy.context.view_layer.update()
def chave(arm, quadro):
    for pb in arm.pose.bones:
        if pb.name.startswith(('J_Sec', 'J_Adj')): continue
        pb.keyframe_insert('rotation_quaternion', frame=quadro)
        if pb.name in ('hips', 'J_Bip_C_Hips'): pb.keyframe_insert('location', frame=quadro)
def anima(arm, roteiro, nome='acao'):
    """roteiro: [(quadro, pose), ...]"""
    arm.animation_data_create()
    act = bpy.data.actions.new(nome); arm.animation_data.action = act
    for q, pose in roteiro: aplica(arm, pose); chave(arm, q)
    return act
# ------------------- poses do Ren (personagem olhando para -y)
BASE = {'hips': (0, 0, 1), 'spine': (0, .03, 1), 'chest': (0, .02, 1), 'neck': (0, -.05, 1), 'head': (0, -.05, 1),
        'upper_arm.L': (.22, .02, -1), 'forearm.L': (.12, -.18, -1), 'hand.L': (.08, -.15, -1),
        'upper_arm.R': (-.22, .02, -1), 'forearm.R': (-.12, -.18, -1), 'hand.R': (-.08, -.15, -1),
        'thigh.L': (.05, 0, -1), 'shin.L': (.02, .02, -1), 'foot.L': (0, -1, -.35),
        'thigh.R': (-.05, 0, -1), 'shin.R': (-.02, .02, -1), 'foot.R': (0, -1, -.35)}
def p(**mud):
    d = dict(BASE); d.update({k.replace('_L', '.L').replace('_R', '.R'): v for k, v in mud.items()}); return d
RESPIRA = p(chest=(0, .0, 1), head=(0, -.08, 1))
GUARDA = p(raiz=(0, 0, -.04), thigh_L=(.12, -.35, -1), shin_L=(.05, .05, -1), thigh_R=(-.1, .25, -1), shin_R=(-.03, .35, -1),
           upper_arm_R=(-.35, -.3, -.6), forearm_R=(-.1, -1, .4), hand_R=(-.05, -1, .5),
           upper_arm_L=(.4, -.2, -.7), forearm_L=(.2, -.8, -.3), chest=(-.05, -.08, 1), head=(.03, -.12, 1))
# golpe com a tocha (mão direita): levanta por cima do ombro e desce na frente
GOLPE_ARMA = p(raiz=(0, .03, -.03), chest=(-.12, .12, 1, 25), head=(0, -.05, 1),
               upper_arm_R=(-.45, .25, .85), forearm_R=(-.1, .6, .8), hand_R=(0, .7, .7),
               upper_arm_L=(.5, -.4, -.5), forearm_L=(.3, -.9, 0),
               thigh_L=(.12, -.3, -1), shin_L=(.04, .1, -1), thigh_R=(-.1, .2, -1), shin_R=(-.04, .3, -1))
GOLPE_FIM = p(raiz=(0, -.12, -.1), spine=(0, -.25, 1), chest=(.08, -.35, 1, -25), head=(0, -.3, 1),
              upper_arm_R=(-.15, -.9, -.25), forearm_R=(0, -1, -.45), hand_R=(0, -1, -.6),
              upper_arm_L=(.55, .3, -.6), forearm_L=(.3, .1, -1),
              thigh_L=(.1, -.6, -1), shin_L=(.03, .15, -1), thigh_R=(-.1, .45, -1), shin_R=(-.03, .6, -1))
ATINGIDO = p(raiz=(0, .1, -.02), spine=(0, .25, 1), chest=(-.1, .35, 1, 12), head=(.1, .4, 1),
             upper_arm_R=(-.6, .1, -.4), forearm_R=(-.5, -.5, 0), upper_arm_L=(.7, .1, -.3), forearm_L=(.6, -.4, .1),
             thigh_L=(.05, -.25, -1), thigh_R=(-.06, .1, -1), shin_R=(-.02, .25, -1))
OFEGANTE = p(raiz=(0, -.02, -.12), spine=(0, -.45, 1), chest=(0, -.6, 1), head=(0, -.35, 1),
             upper_arm_L=(.25, -.6, -1), forearm_L=(-.1, -.15, -1), hand_L=(-.1, -.2, -1),
             upper_arm_R=(-.25, -.6, -1), forearm_R=(.1, -.15, -1), hand_R=(.1, -.2, -1),
             thigh_L=(.1, -.35, -1), shin_L=(.04, .3, -1), thigh_R=(-.1, -.35, -1), shin_R=(-.04, .3, -1))

# ------------------- mão fechada (VRoid tem dedos): dobra cada falange em direção à palma
DOBRA = {1: 70, 2: 90, 3: 60}; DOBRA_POL = {1: 40, 2: 50, 3: 40}
def fecha_mao_ren(arm, s, quanto=1.0):
    # Ren (modelo próprio): dedos1/dedos2 (quatro dedos juntos) e polegar; palma olha para o corpo no descanso
    P = arm.pose.bones; mao = P.get(f'hand.{s}')
    if mao is None or f'dedos1.{s}' not in P: return
    k = 1 if s == 'L' else -1
    Rh = mao.matrix.to_3x3() @ mao.bone.matrix_local.to_3x3().inverted()
    palma = (Rh @ V((-k, 0, 0))).normalized()
    for n, ang in ((f'dedos1.{s}', 85), (f'dedos2.{s}', 95), (f'polegar.{s}', 45)):
        pb = P[n]; bpy.context.view_layer.update(); M = pb.matrix.copy(); d = M.to_3x3().col[1].normalized()
        eixo = d.cross(palma).normalized(); q = mathutils.Quaternion(eixo, math.radians(ang * quanto))
        R = (q.to_matrix() @ M.to_3x3()).to_4x4(); R.translation = M.translation; pb.matrix = R
    bpy.context.view_layer.update()
def fecha_mao(arm, s, quanto=1.0):
    P = arm.pose.bones
    mao = P.get(f'J_Bip_{s}_Hand')
    if mao is None: return fecha_mao_ren(arm, s, quanto)
    Rh = mao.matrix.to_3x3() @ mao.bone.matrix_local.to_3x3().inverted()
    palma = (Rh @ V((0, 0, -1))).normalized()                    # no T-pose do VRoid a palma olha para baixo
    for dedo in ('Index', 'Middle', 'Ring', 'Little', 'Thumb'):
        for j in (1, 2, 3):
            pb = P.get(f'J_Bip_{s}_{dedo}{j}')
            if pb is None: continue
            filho = P.get(f'J_Bip_{s}_{dedo}{j + 1}')
            alvo = filho.bone.head_local if filho else pb.bone.tail_local
            dl = (pb.bone.matrix_local.to_3x3().inverted() @ (alvo - pb.bone.head_local)).normalized()
            M = pb.matrix.copy(); d = (M.to_3x3() @ dl).normalized()
            if dedo == 'Thumb':
                eixo = d.cross(palma).normalized(); ang = DOBRA_POL[j]
            else:
                eixo = d.cross(palma).normalized(); ang = DOBRA[j]
            q = mathutils.Quaternion(eixo, math.radians(ang * quanto))
            R = (q.to_matrix() @ M.to_3x3()).to_4x4(); R.translation = M.translation; pb.matrix = R
            bpy.context.view_layer.update()
_aplica_dir = aplica
def aplica(arm, pose):
    _aplica_dir(arm, pose)
    for s in pose.get('fecha', ()): fecha_mao(arm, s)
