import bpy,math,sys,numpy as np
from mathutils import Vector
which,out,W,H,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
P=dict(#seed, amp, base freq, rough kind, water level, sun elev, sun az(deg from view), cam height, lens, fogDist, fogcol, colours
peaks=(7,2.6,.16,'ridge',-.05,7,38,.32,42,26,(.62,.68,.78),((.16,.15,.14),(.86,.88,.92))),
lake=(21,1.5,.2,'ridge',.24,4,-24,.42,34,17,(.95,.72,.52),((.10,.12,.07),(.24,.2,.15))),
dunes=(3,.55,.32,'dune',None,16,62,.75,40,24,(.86,.74,.62),((.72,.42,.2),(.8,.52,.28))),
hills=(12,.75,.22,'soft',None,9,-46,1.05,58,13,(.86,.84,.74),((.2,.26,.07),(.36,.33,.12))),
coast=(31,1.1,.17,'soft',.34,2.2,12,.62,36,15,(.9,.55,.42),((.06,.07,.05),(.16,.13,.1))),
lake2=(55,1.7,.19,'ridge',.24,8,34,.42,40,20,(.6,.72,.84),((.09,.12,.08),(.3,.27,.2))),
dusk=(71,2.5,.17,'ridge',-.05,1.6,165,.34,44,30,(.62,.46,.56),((.2,.16,.15),(.9,.86,.88))),
shore=(8,1.2,.17,'ridge',.32,12,-60,.55,30,18,(.68,.8,.88),((.08,.11,.05),(.22,.2,.12))),
snow=(44,2.9,.15,'ridge',None,24,70,.9,46,40,(.6,.72,.88),((.2,.2,.22),(.93,.95,1))))[which]
seed,amp,fr,kind,water,el,az,ch,lens,fd,fc,(c1,c2)=P;rng=np.random.default_rng(seed)
def noise(x,y,s):
    r=np.random.default_rng(s);g=r.random((256,256))*2*np.pi;xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);xf=x-xi;yf=y-yi;f=lambda t:t*t*t*(t*(t*6-15)+10)
    d=lambda i,j:np.cos(g[(xi+i)%256,(yi+j)%256])*(xf-i)+np.sin(g[(xi+i)%256,(yi+j)%256])*(yf-j);u,v=f(xf),f(yf);return ((d(0,0)*(1-u)+d(1,0)*u)*(1-v)+(d(0,1)*(1-u)+d(1,1)*u)*v)*1.5
N=1100;xs=np.linspace(-13,13,N);ys=np.linspace(0,1,N)**1.5*30+.2;X,Y=np.meshgrid(xs*1,ys);X=X*(.12+Y/18)
if kind=='dune':
    wx=X+.9*noise(X*.3,Y*.3,seed+9);Z=amp*(1-np.abs(noise(wx*fr*1.3,Y*fr*2.1,seed))*2)**2;Z+=amp*.5*(1-np.abs(noise(wx*.7,Y*1.1,seed+1))*2)**2+.0035*np.sin((X*2.2+Y*9+2.4*noise(X*1.3,Y*1.3,5))*9)
else:
    Z=0;a=1;f=fr;w=1
    wx=X+1.3*noise(X*.22,Y*.22,seed+7);wy=Y+1.3*noise(X*.22,Y*.22,seed+8)
    for o in range(9):
        n=noise(wx*f+o*7,wy*f+o*3,seed+20+o)
        n=(1-np.abs(n)*1.6)**2 if kind=='ridge' else n*.5+.5
        Z=Z+n*a*w
        if kind=='ridge': w=np.clip(n*1.25,0,1)
        a*=.48 if kind=='ridge' else .36;f*=2.05
    Z=(Z-np.percentile(Z,8))*amp*.62
near=np.clip((Y-1.5)/7,0,1);near=near*near*(3-2*near);Z=Z*(.10+.9*near) if kind!='dune' else Z*(.5+.5*near)
v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(N*N).reshape(N,N);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('t');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.ravel());me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,4));me.update();me.polygons.foreach_set('use_smooth',np.ones(len(q),bool))
o=bpy.data.objects.new('t',me);sc.collection.objects.link(o)
def fogged(m,surf):
    n=m.node_tree.nodes;l=m.node_tree.links;cd=n.new('ShaderNodeCameraData');mp=n.new('ShaderNodeMapRange');mp.inputs[1].default_value=2;mp.inputs[2].default_value=fd;mp.inputs[4].default_value=.93;mp.interpolation_type='SMOOTHSTEP';l.new(cd.outputs['View Distance'],mp.inputs[0]);e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*fc,1);e.inputs[1].default_value=.62;x=n.new('ShaderNodeMixShader');l.new(mp.outputs[0],x.inputs[0]);l.new(surf,x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);l.new(x.outputs[0],n['Material Output'].inputs[0])
m=bpy.data.materials.new('g');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=.9
g=n.new('ShaderNodeNewGeometry');sx=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Normal'],sx.inputs[0]);tx=n.new('ShaderNodeTexNoise');tx.inputs['Scale'].default_value=5;tx.inputs['Detail'].default_value=10;ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';l.new(tx.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.55;l.new(sx.outputs[2],ad.inputs[2]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);r.color_ramp.elements[0].position=.86;r.color_ramp.elements[1].position=1.08 if 0 else 1.0;l.new(ad.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
t2=n.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=26;t2.inputs['Detail'].default_value=12;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12 if kind=='dune' else .7;bp.inputs['Distance'].default_value=.03;l.new(t2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);fogged(m,b.outputs[0]);me.materials.append(m)
if water is not None:
    bpy.ops.mesh.primitive_plane_add(size=200,location=(0,60,water));p=bpy.context.object;k=bpy.data.materials.new('w');k.use_nodes=True;n=k.node_tree.nodes;l=k.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(.01,.02,.03,1);b.inputs['Roughness'].default_value=.04;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,5,1);l.new(tc.outputs['Object'],mp.inputs[0]);t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.4;t.inputs['Detail'].default_value=6;l.new(mp.outputs[0],t.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.10;bp.inputs['Distance'].default_value=.05;l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);p.data.materials.append(k)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree.nodes;sk=n.new('ShaderNodeTexSky')
for t in('NISHITA','MULTIPLE_SCATTERING','SINGLE_SCATTERING'):
    try: sk.sky_type=t;break
    except Exception: pass
sk.sun_elevation=math.radians(el);sk.sun_rotation=math.radians(az);sk.sun_intensity=.35;sk.sun_size=math.radians(.9)
try: sk.dust_density=2.4
except Exception:
    try: sk.aerosol_density=2.2
    except Exception: pass
w.node_tree.links.new(sk.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=.32 if el<10 else .2
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
ground=float(Z[np.argmin(abs(ys-.6)),N//2]);cz=max(ground,water or -9)+ch;co.location=(0,.1,cz);co.rotation_euler=(Vector((0,12,cz+.55))-Vector(co.location)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.clip_end=500
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.max_bounces=5
r.resolution_x=W;r.resolution_y=H;r.filepath=out;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
