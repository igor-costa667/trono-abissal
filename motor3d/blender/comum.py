# Coisas comuns das cenas de teste do Blender: luz de masmorra, câmera, render.
import bpy, math, mathutils
def eevee():
    sc = bpy.context.scene
    ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in ids else 'BLENDER_EEVEE'
def luz_estudio(forca=1.0):
    sc = bpy.context.scene
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.05, 0.05, 0.06, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1.0
    for nome, rot, e, cor in (('chave', (0.9, 0, 0.7), 4, (1, .95, .9)), ('recorte', (1.2, 0, 3.6), 3, (.7, .8, 1))):
        L = bpy.data.objects.new(nome, bpy.data.lights.new(nome, 'SUN')); sc.collection.objects.link(L)
        L.rotation_euler = rot; L.data.energy = e * forca; L.data.color = cor
def camera(alvo, dist, ang_h=0, alt=0.1, lente=50):
    sc = bpy.context.scene
    cam = sc.camera
    if cam is None:
        cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.lens = lente
    a = math.radians(ang_h); alvo = mathutils.Vector(alvo)
    cam.location = alvo + mathutils.Vector((math.sin(a) * dist, -math.cos(a) * dist, alt))
    cam.rotation_euler = (alvo - cam.location).to_track_quat('-Z', 'Y').to_euler()
    return cam
def render(arq, w=540, h=960):
    sc = bpy.context.scene; sc.render.resolution_x = w; sc.render.resolution_y = h
    sc.render.filepath = arq; bpy.ops.render.render(write_still=True)
