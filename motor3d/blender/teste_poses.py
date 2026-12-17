import bpy, sys
sys.path.insert(0, '/home/claude/trono-abissal/motor3d/blender'); import comum, poses
bpy.ops.wm.open_mainfile(filepath='/home/claude/blender/ren_rig.blend')
arm = bpy.data.objects['Ren']
comum.eevee(); comum.luz_estudio()
bpy.context.scene.eevee.taa_render_samples = 16
for i, nome in enumerate(['RESPIRA', 'GUARDA', 'GOLPE_ARMA', 'GOLPE_FIM', 'ATINGIDO', 'OFEGANTE']):
    poses.aplica(arm, getattr(poses, nome))
    comum.camera((0, 0, 0.85), 3.4, 55, 0.2); comum.render(f'/home/claude/blender/p_{i}.png', 360, 640)
