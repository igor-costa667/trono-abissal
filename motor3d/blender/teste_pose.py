import bpy, sys, math
sys.path.insert(0, '/home/claude/trono-abissal/motor3d/blender'); import comum
bpy.ops.wm.open_mainfile(filepath='/home/claude/blender/ren_rig.blend')
arm = bpy.data.objects['Ren']; P = arm.pose.bones
for b in P: b.rotation_mode = 'XYZ'
def r(n, x=0, y=0, z=0): P[n].rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
# braços para baixo, cotovelo dobrado, passo, cabeça virada
r('upper_arm.L', 0, 0, 0); r('upper_arm.R')
import mathutils
for s, k in (('L', 1), ('R', -1)):
    P[f'upper_arm.{s}'].rotation_mode = 'QUATERNION'
comum.eevee(); comum.luz_estudio()
def pose(rx):
    for s, k in (('L', 1), ('R', -1)):
        r(f'upper_arm.{s}', 0, 0, 0)
pose(0)
# usa rotação no espaço local de cada osso: eixo X dobra, Z abre/fecha
for s, k in (('L', 1), ('R', -1)):
    P[f'upper_arm.{s}'].rotation_mode = 'XYZ'
    r(f'upper_arm.{s}', 0, 0, 38 * k)     # desce o braço
    r(f'forearm.{s}', 25, 0, 0)
r('thigh.L', -25); r('shin.L', 30); r('head', 0, 0, 20); r('chest', 5, 0, 0)
bpy.context.view_layer.update()
comum.camera((0, 0, 0.9), 3.2, 0, 0.1); comum.render('/home/claude/blender/pose_0.png')
comum.camera((0, 0, 0.9), 3.2, 50, 0.1); comum.render('/home/claude/blender/pose_1.png')
