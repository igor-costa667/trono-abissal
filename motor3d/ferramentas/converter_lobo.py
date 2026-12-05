# Converte o lobo do Igor (FBX do Tripo, já com esqueleto) para o motor 3D: reduz a malha, acha os olhos, escala e exporta GLB.
import bpy, sys, json, math, mathutils
from PIL import Image
fbx, saida, texdir = sys.argv[1], sys.argv[2], sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
# 1) olhos: vértices cuja cor da textura é laranja/amarela forte
img = Image.open(texdir + '/black_wolf_3d_model_basecolor.jpg').convert('RGB'); W, H = img.size; px = img.load()
uv = me.data.uv_layers.active.data
olhos = []
for poly in me.data.polygons:
    for li in poly.loop_indices:
        u, v = uv[li].uv; r, g, b = px[min(W - 1, int(u * W)), min(H - 1, int((1 - v) * H))]
        if r > 150 and g > 70 and b < 80 and r - b > 110:
            olhos.append(me.matrix_world @ me.data.vertices[me.data.loops[li].vertex_index].co)
print('pontos de olho', len(olhos))
cent = {}
for s in (1, -1):
    pts = [p for p in olhos if p.y * s > 0 and p.x > 0.25 and p.z > 0.25]
    if pts: c = sum(pts, mathutils.Vector()) / len(pts); cent['esq' if s > 0 else 'dir'] = [c.x, c.y, c.z]; print(s, len(pts), c)
# 2) reduz a malha (os grupos de vértices/pesos acompanham)
bpy.context.view_layer.objects.active = me
dec = me.modifiers.new('dec', 'DECIMATE'); dec.ratio = 0.085
bpy.ops.object.modifier_move_to_index(modifier='dec', index=0)
bpy.ops.object.modifier_apply(modifier='dec')
print('faces depois', len(me.data.polygons))
# 3) material simples: só cor e normal (o resto vira parâmetro no motor)
mat = me.data.materials[0]; nt = mat.node_tree; bsdf = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]
for inp in ('Metallic', 'Roughness'):
    for l in list(bsdf.inputs[inp].links): nt.links.remove(l)
bsdf.inputs['Metallic'].default_value = 0.0; bsdf.inputs['Roughness'].default_value = 0.8
# 4) escala: ombro (0,33) vira 1,22 m, a mesma unidade do lobo procedural (tamanho 1 = lobo comum)
k = 1.22 / 0.33
for o in (arm,): o.scale = (k, k, k)
bpy.ops.object.select_all(action='SELECT'); bpy.context.view_layer.objects.active = arm
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.export_scene.gltf(filepath=saida, export_format='GLB', export_skins=True, export_animations=False, export_yup=True,
    export_image_format='JPEG', export_jpeg_quality=85, export_apply=False)
# olhos no espaço do GLB (Y para cima: x, z, -y), já escalados
json.dump({k2: [v[0] * k, v[2] * k, -v[1] * k] for k2, v in cent.items()} | {'escala_original': k}, open(saida.replace('.glb', '_olhos.json'), 'w'))
