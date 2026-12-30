"""Blender Cycles blockout renderer driven by an OMEGA manifest.
Run: blender -b -P templates/blender_scene.py -- project.json output_dir
This creates a simple proxy scene only; it is not a hero-asset generator.
"""
import bpy, json, sys, os, math
from pathlib import Path
from mathutils import Vector

def parse_args():
    if '--' not in sys.argv: raise RuntimeError('Expected -- project.json output_dir')
    args=sys.argv[sys.argv.index('--')+1:]
    if len(args)<2: raise RuntimeError('Expected -- project.json output_dir')
    return Path(args[0]).resolve(),Path(args[1]).resolve()

def yup(v): return Vector((v[0],-v[2],v[1]))

def main():
    manifest_path,out=parse_args();P=json.loads(manifest_path.read_text(encoding='utf-8'));out.mkdir(parents=True,exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True);scene=bpy.context.scene
    scene.render.engine='CYCLES';scene.cycles.samples=int(P.get('render',{}).get('samples',32));scene.cycles.seed=int(P.get('seed',0));scene.cycles.use_denoising=True
    scene.render.resolution_x=int(P['width']);scene.render.resolution_y=int(P['height']);scene.render.resolution_percentage=int(P.get('render',{}).get('resolution_percentage',100))
    scene.render.fps=int(P['fps']);scene.frame_start=1;total=round(float(P['duration'])*int(P['fps']));scene.frame_end=total
    scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.image_settings.color_depth='8';scene.render.filepath=str(out/'f')
    scene.view_settings.view_transform='AgX' if hasattr(scene.view_settings,'view_transform') else scene.view_settings.view_transform
    world=bpy.data.worlds.new('OMEGA World');world.use_nodes=True;world.node_tree.nodes['Background'].inputs['Color'].default_value=(0.08,0.1,0.16,1);world.node_tree.nodes['Background'].inputs['Strength'].default_value=.35;scene.world=world
    mat=bpy.data.materials.new('Core | blue metal');mat.diffuse_color=(.22,.42,.8,1);mat.use_nodes=True;bsdf=mat.node_tree.nodes.get('Principled BSDF');bsdf.inputs['Base Color'].default_value=(.12,.3,.72,1);bsdf.inputs['Metallic'].default_value=.8;bsdf.inputs['Roughness'].default_value=.24
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1,location=(0,0,0));hero=bpy.context.object;hero.name='OMEGA Core';hero.data.materials.append(mat)
    bevel=hero.modifiers.new('Micro bevel','BEVEL');bevel.width=.015;bevel.segments=2
    bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-2.2));floor=bpy.context.object;floor.name='Ground';floor_mat=bpy.data.materials.new('Ground | charcoal');floor_mat.diffuse_color=(.025,.03,.05,1);floor.data.materials.append(floor_mat)
    bpy.ops.object.light_add(type='AREA',location=(4,5,5));key=bpy.context.object;key.name='Key';key.data.energy=900;key.data.shape='DISK';key.data.size=5;key.rotation_euler=(math.radians(25),0,math.radians(35))
    bpy.ops.object.light_add(type='AREA',location=(-4,2,-1));rim=bpy.context.object;rim.name='Warm rim';rim.data.energy=500;rim.data.color=(1,.32,.08);rim.data.size=3;rim.rotation_euler=(math.radians(65),0,math.radians(-35))
    cam_data=bpy.data.cameras.new('OMEGA Camera');cam=bpy.data.objects.new('OMEGA Camera',cam_data);scene.collection.objects.link(cam);scene.camera=cam
    for frame in range(total):
        t=frame/int(P['fps']);shot=next((x for x in P['shots'] if x['start']<=t<x['end']),P['shots'][-1]);u=max(0,min(1,(t-shot['start'])/(shot['end']-shot['start'])))
        u=u*u*(3-2*u);c=shot['camera'];cam.location=yup(c['from']).lerp(yup(c['to']),u);direction=yup(c['target'])-cam.location;cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler();cam.data.lens=float(c['lens_mm']);cam.keyframe_insert(data_path='location',frame=frame+1);cam.keyframe_insert(data_path='rotation_euler',frame=frame+1);cam.data.keyframe_insert(data_path='lens',frame=frame+1)
        hero.rotation_euler=(t*.18,t*.32,0);hero.keyframe_insert(data_path='rotation_euler',frame=frame+1)
    # Linear interpolation keeps camera motion predictable; use manifest curves for richer motion.
    scene.render.filepath=str(out/'f');bpy.ops.render.render(animation=True)
    print(f'OMEGA Blender blockout complete: {total} frames at {P["fps"]} fps -> {out}')
if __name__=='__main__':main()
