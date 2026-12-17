# Importa um personagem do VRoid (.vrm) no Blender sem complemento: o .vrm é um glTF por dentro.
# Liga os ossos auxiliares de torção (J_Aim/J_Roll) aos ossos do corpo, limpa sobras e salva o .blend.
# Uso: python3 importa_vroid.py <personagem.vrm> <saida.blend> [nome]
import bpy, sys, os, shutil, tempfile
vrm, saida = sys.argv[-3], sys.argv[-2]; nome = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
tmp = os.path.join(tempfile.mkdtemp(), 'p.glb'); shutil.copy(vrm, tmp)
bpy.ops.import_scene.gltf(filepath=tmp)
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere') or (o.type == 'EMPTY' and o.name.endswith('_end')): bpy.data.objects.remove(o)
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; arm.name = nome
P = arm.pose.bones
# a frente tem que ser -y (como o Ren): se a ponta do pé fica em +y, o modelo veio de costas e gira 180°
pe, ponta = arm.data.bones.get('J_Bip_L_Foot'), arm.data.bones.get('J_Bip_L_ToeBase')
if pe and ponta and ponta.head_local.y > pe.head_local.y:
    import math
    bpy.ops.object.select_all(action='SELECT'); bpy.context.view_layer.objects.active = arm
    for o in bpy.context.selected_objects:
        if o.parent is None: o.rotation_euler.z += math.pi
    bpy.context.view_layer.update()
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    print('girado 180 graus (veio de costas)')
seg = {}
for s in 'LR':
    seg |= {f'J_Aim_{s}_TopsUpperArm': f'J_Bip_{s}_UpperArm', f'J_Roll_{s}_UpperArm': f'J_Bip_{s}_UpperArm',
            f'J_Roll_{s}_Elbow': f'J_Bip_{s}_LowerArm', f'J_Roll_{s}_LowerArm': f'J_Bip_{s}_LowerArm', f'J_Roll_{s}_Hand': f'J_Bip_{s}_Hand',
            f'J_Aim_{s}_Shoulder': f'J_Bip_{s}_Shoulder', f'J_Aim_{s}_UpperLeg': f'J_Bip_{s}_UpperLeg', f'J_Roll_{s}_UpperLeg': f'J_Bip_{s}_UpperLeg'}
n = 0
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); E = arm.data.edit_bones
for aux, alvo in seg.items():
    if aux in E and alvo in E:
        E[aux].use_connect = False; E[aux].parent = E[alvo]; n += 1
bpy.ops.object.mode_set(mode='OBJECT')
print('ossos auxiliares ligados', n)
face = [o for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys and any('Fcl_EYE_Close' in k.name for k in o.data.shape_keys.key_blocks)]
print('rosto', face[0].name if face else 'sem expressões')
bpy.ops.wm.save_as_mainfile(filepath=saida)
