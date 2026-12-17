# Filhote de lobo no Blender: parte do lobo do Igor (Tripo), com proporção de filhote (cabeça grande, pernas curtas),
# pelo cinza e olhos amarelos. Uso: python3 modela_filhote.py <vorgath.glb> <olhos.json> <saida.blend>
import bpy, sys, json, mathutils
glb, olhos_json, saida = sys.argv[-3:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
arm.name = 'Filhote'; me.name = 'Filhote_corpo'
# olhos amarelos (pontos com brilho) juntados à malha e presos ao osso da cabeça, antes de mudar a proporção
o = json.load(open(olhos_json))
olho_mat = bpy.data.materials.new('olho_amarelo')
b2 = olho_mat.node_tree.nodes['Principled BSDF']; b2.inputs['Base Color'].default_value = (1, .75, .1, 1)
b2.inputs['Emission Color'].default_value = (1, .7, .05, 1); b2.inputs['Emission Strength'].default_value = 1.2
me.data.materials.append(olho_mat); im = len(me.data.materials) - 1
for lado in ('esq', 'dir'):
    x, y, z = o[lado]; p = mathutils.Vector((x, -z, y))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.034, location=p, segments=16, ring_count=8); s = bpy.context.object
    s.data.materials.append(olho_mat)
    vg = s.vertex_groups.new(name='tripo::Head_0'); vg.add([v.index for v in s.data.vertices], 1.0, 'REPLACE')
    bpy.ops.object.select_all(action='DESELECT'); s.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active = me
    bpy.ops.object.join()
# 1) proporção de filhote no esqueleto (pose), depois vira a pose de descanso
P = arm.pose.bones
P['tripo::Head_0'].scale = (1.45, 1.45, 1.45)
# boca fechada (o modelo veio rosnando): gira a mandíbula 0,42 rad no eixo do lado
pj = P['Mandibula']; bpy.context.view_layer.update()
M = pj.matrix.copy(); R = mathutils.Matrix.Rotation(-0.42, 4, 'Y')
T = mathutils.Matrix.Translation(M.translation); pj.matrix = T @ R @ T.inverted() @ M
for n in P.keys():
    if 'Limb_1' in n or 'Limb_2' in n: P[n].scale = (1, .78, 1)
    if 'Tail' in n: P[n].scale = (.8, .8, .8)
P['tripo::Spine_1'].scale = (1, .85, 1)
bpy.context.view_layer.update()
bpy.context.view_layer.objects.active = me
mod = [m for m in me.modifiers if m.type == 'ARMATURE'][0]
bpy.ops.object.modifier_apply(modifier=mod.name)
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='POSE')
bpy.ops.pose.select_all(action='SELECT'); bpy.ops.pose.armature_apply(selected=False); bpy.ops.object.mode_set(mode='OBJECT')
m2 = me.modifiers.new('Armature', 'ARMATURE'); m2.object = arm
# 2) pelo cinza: tira a cor do pelo preto e clareia
mat = me.data.materials[0].copy(); me.data.materials[0] = mat; nt = mat.node_tree
tex = [n for n in nt.nodes if n.type == 'TEX_IMAGE' and n.image and 'normal' not in n.image.name.lower()][0]
bsdf = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]
bw = nt.nodes.new('ShaderNodeRGBToBW'); cr = nt.nodes.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (0.16, 0.155, 0.15, 1)
cr.color_ramp.elements[1].position = 0.2; cr.color_ramp.elements[1].color = (0.62, 0.6, 0.56, 1)
nt.links.new(tex.outputs['Color'], bw.inputs['Color']); nt.links.new(bw.outputs['Val'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], bsdf.inputs['Base Color'])
bsdf.inputs['Roughness'].default_value = 0.85
# 4) tamanho de filhote: ombro ~0,45 m
arm.scale = (0.37, 0.37, 0.37)
bpy.ops.wm.save_as_mainfile(filepath=saida)
print('ok filhote')
