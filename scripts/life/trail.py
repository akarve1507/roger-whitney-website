"""One walk, one day: a camera that follows a path through a valley and stops at six places"""
import bpy,math,sys,numpy as np
from mathutils import Vector
mode,out,W,H,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def noise(x,y,s):
    r=np.random.default_rng(s);g=r.random((256,256))*2*np.pi;xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);xf=x-xi;yf=y-yi;f=lambda t:t*t*t*(t*(t*6-15)+10)
    d=lambda i,j:np.cos(g[(xi+i)%256,(yi+j)%256])*(xf-i)+np.sin(g[(xi+i)%256,(yi+j)%256])*(yf-j);u,v=f(xf),f(yf);return ((d(0,0)*(1-u)+d(1,0)*u)*(1-v)+(d(0,1)*(1-u)+d(1,1)*u)*v)*1.5
px=lambda y:.75*np.sin(y*.42)+.38*np.sin(y*.93+1.1)
def ridge(x,y,s,f,o=9,rid=True):
    Z=0;a=1;w=1;wx=x+1.1*noise(x*.22,y*.22,s+7);wy=y+1.1*noise(x*.22,y*.22,s+8)
    for k in range(o):
        n=noise(wx*f+k*7,wy*f+k*3,s+20+k);n=(1-np.abs(n)*1.6)**2 if rid else n;Z=Z+n*a*(w if rid else 1)
        if rid: w=np.clip(n*1.25,0,1)
        a*=.48;f*=2.05
    return Z
def height(X,Y):
    d=X-px(Y);ad=np.abs(d);up=np.clip((ad-.28)/3.4,0,1);up=up*up*(3-2*up)
    big=ridge(X,Y,31,.17)*2.5-1.0;small=ridge(X,Y,77,.7,7,False)
    Z=up*np.maximum(big,0)*(.8+.35*up)+.085*small*np.clip(ad/.35,.1,1)+.05*np.sin(Y*.7)
    lake=np.exp(-(((X-px(9.6)-1.75)/1.35)**2+((Y-10.2)/1.7)**2)**1.6);Z=Z*(1-lake*.93)-.20*lake
    return Z,d
def grid(xs,ys):
    X,Y=np.meshgrid(xs,ys);Z,d=height(X,Y);n,m=X.shape;v=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange(n*m).reshape(n,m);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('t');me.vertices.add(len(v));me.vertices.foreach_set('co',v.astype('f').ravel());me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.astype('i').ravel());me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype='i'));me.update();me.polygons.foreach_set('use_smooth',np.ones(len(q),bool))
    t=me.attributes.new('trod','FLOAT','POINT');k=.055+.02*noise(X*3,Y*3,5);p=np.clip(1-(np.abs(d+.03*noise(Y*5,X*5,6))-k)/.03,0,1);t.data.foreach_set('value',p.astype('f').ravel())
    o=bpy.data.objects.new('t',me);sc.collection.objects.link(o);return me
def cols():
    a=np.linspace(-1,1,1500);return np.sign(a)*np.abs(a)**1.7*13
me=grid(cols(),np.linspace(-6,36,2100))
m=bpy.data.materials.new('g');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=.9
N=lambda t,**k:(lambda q:([setattr(q,a,v) for a,v in k.items()],q)[1])(n.new(t))
g=N('ShaderNodeNewGeometry');sx=N('ShaderNodeSeparateXYZ');l.new(g.outputs['Normal'],sx.inputs[0]);pz=N('ShaderNodeSeparateXYZ');l.new(g.outputs['Position'],pz.inputs[0]);tx=N('ShaderNodeTexNoise');tx.inputs['Scale'].default_value=6;tx.inputs['Detail'].default_value=11
def math_(op,a,b_=None,c=None):
    q=N('ShaderNodeMath',operation=op)
    for i,v in enumerate((a,b_,c)):
        if v is None: continue
        if isinstance(v,(int,float)): q.inputs[i].default_value=v
        else: l.new(v,q.inputs[i])
    return q.outputs[0]
def ramp(v,stops):
    q=N('ShaderNodeValToRGB');e=q.color_ramp.elements;e[0].position,e[0].color=stops[0][0],(*stops[0][1],1);e[1].position,e[1].color=stops[-1][0],(*stops[-1][1],1)
    for p,c in stops[1:-1]: z=e.new(p);z.color=(*c,1)
    l.new(v,q.inputs[0]);return q.outputs[0]
def mix(f,a,c):
    q=N('ShaderNodeMix',data_type='RGBA');l.new(f,q.inputs[0]);l.new(a,q.inputs[6]);l.new(c,q.inputs[7]);return q.outputs[2]
rock=ramp(tx.outputs[0],[(.3,(.075,.07,.066)),(.7,(.23,.205,.18))])
tg=N('ShaderNodeTexNoise');tg.inputs['Scale'].default_value=38;tg.inputs['Detail'].default_value=8;grass=ramp(tg.outputs[0],[(.32,(.045,.06,.018)),(.52,(.13,.135,.04)),(.72,(.30,.24,.09))])
steep=math_('MULTIPLY_ADD',tx.outputs[0],.3,sx.outputs[2]);fg=ramp(steep,[(.88,(0,0,0)),(1.0,(1,1,1))]);c=mix(fg,rock,grass)
sn=math_('ADD',math_('MULTIPLY',pz.outputs[2],.42),math_('MULTIPLY',steep,.55));fs=ramp(sn,[(.98,(0,0,0)),(1.0,(1,1,1))]) if 0 else None
q=math_('SUBTRACT',math_('ADD',math_('MULTIPLY',pz.outputs[2],.55),math_('MULTIPLY',steep,.75)),1.02);fs=math_('MINIMUM',math_('MAXIMUM',math_('MULTIPLY',q,7.),0.),1.);wh=N('ShaderNodeRGB');wh.outputs[0].default_value=(.88,.91,.96,1);c=mix(fs,c,wh.outputs[0])
at=N('ShaderNodeAttribute',attribute_name='trod');dirt=ramp(tg.outputs[0],[(.3,(.25,.17,.10)),(.7,(.46,.34,.22))]);c=mix(math_('MULTIPLY',at.outputs['Fac'],.92),c,dirt);l.new(c,b.inputs['Base Color'])
t2=N('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=60;t2.inputs['Detail'].default_value=9;bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.75;bp.inputs['Distance'].default_value=.02;l.new(t2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
FOG=[]
def fogged(m):
    n=m.node_tree.nodes;l=m.node_tree.links;cd=n.new('ShaderNodeCameraData');mp=n.new('ShaderNodeMapRange');mp.inputs[1].default_value=1.5;mp.inputs[2].default_value=26;mp.inputs[4].default_value=.9;mp.interpolation_type='SMOOTHSTEP';l.new(cd.outputs['View Distance'],mp.inputs[0]);e=n.new('ShaderNodeEmission');x=n.new('ShaderNodeMixShader');l.new(mp.outputs[0],x.inputs[0]);l.new(n['Principled BSDF'].outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);l.new(x.outputs[0],n['Material Output'].inputs[0]);FOG.append(e)
fogged(m);me.materials.append(m)
bpy.ops.mesh.primitive_plane_add(size=9,location=(float(px(9.6))+1.75,10.2,-.075));p=bpy.context.object;k=bpy.data.materials.new('w');k.use_nodes=True;nn=k.node_tree.nodes;b=nn['Principled BSDF'];b.inputs['Base Color'].default_value=(.008,.02,.026,1);b.inputs['Roughness'].default_value=.05;t=nn.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9;t.inputs['Detail'].default_value=5;bp=nn.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.07;bp.inputs['Distance'].default_value=.03;k.node_tree.links.new(t.outputs[0],bp.inputs['Height']);k.node_tree.links.new(bp.outputs[0],b.inputs['Normal']);fogged(k);p.data.materials.append(k)
# stones by the way, one pile at every stop
rng=np.random.default_rng(3);STOP=[0.,4.2,8.6,12.6,16.8,21.0]
sm=bpy.data.materials.new('st');sm.use_nodes=True;b=sm.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.85;tn=sm.node_tree.nodes.new('ShaderNodeTexNoise');tn.inputs['Scale'].default_value=9;tn.inputs['Detail'].default_value=9;r_=sm.node_tree.nodes.new('ShaderNodeValToRGB');r_.color_ramp.elements[0].color=(.07,.068,.07,1);r_.color_ramp.elements[1].color=(.36,.33,.29,1);sm.node_tree.links.new(tn.outputs[0],r_.inputs[0]);sm.node_tree.links.new(r_.outputs[0],b.inputs['Base Color'])
def stone(x,y,z,a,b_,c_):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1,location=(x,y,z),rotation=(rng.normal()*.1,rng.normal()*.1,rng.random()*6));o=bpy.context.object;t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=1.1+rng.random();d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.42;o.scale=(a,b_,c_);bpy.ops.object.shade_smooth();o.data.materials.append(sm)
hz=lambda x,y:float(height(np.array([[x]]),np.array([[y]]))[0][0,0])
for s in STOP+[19.4-1.55]:
    y=s+1.55;x=float(px(y))+.27;z=hz(x,y)
    for w,h in((.062,.024),(.05,.02),(.038,.017),(.027,.014),(.016,.011)): stone(x+rng.normal()*.004,y+rng.normal()*.004,z+h*.8,w,w*.84,h);z+=h*1.72
for _ in range(150):
    y=rng.random()*27-1;d=(.1+abs(rng.normal())*.5)*rng.choice([-1,1]);x=float(px(y))+d;a=.006+rng.random()**3*.05
    if hz(x,y)>-.06: stone(x,y,hz(x,y)+a*.2,a,a*(.6+rng.random()*.4),a*.6)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;wn=w.node_tree.nodes;sk=wn.new('ShaderNodeTexSky')
for t in('NISHITA','MULTIPLE_SCATTERING','SINGLE_SCATTERING'):
    try: sk.sky_type=t;break
    except Exception: pass
sk.sun_intensity=.35;sk.sun_size=math.radians(.9)
for a,v in(('dust_density',2.),('aerosol_density',1.8)):
    try: setattr(sk,a,v);break
    except Exception: pass
w.node_tree.links.new(sk.outputs[0],wn['Background'].inputs[0])
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=30;cam.clip_end=300;cam.clip_start=.01
# at each stop: how high the sun is, where it stands, the strength of the sky, the colour of the air
SUN=[(4,28,.36,(.95,.70,.52)),(13,48,.23,(.72,.78,.86)),(30,80,.17,(.62,.74,.88)),(26,-70,.17,(.66,.74,.85)),(10,-42,.25,(.90,.78,.60)),(2.6,170,.42,(.86,.56,.44))]
def pose(t):
    i=min(4,int(t));f=t-i;e=f*f*f*(f*(f*6-15)+10);y=STOP[i]+(STOP[i+1]-STOP[i])*e;x=float(px(y));back=max(0,min(1,(t-4.25)/.75));back=back*back*(3-2*back)
    z=.30+.05*math.sin(e*math.pi)+.13*back;g=max(.0,np.mean([hz(float(px(y+q)),y+q) for q in(-.4,0,.4,.8)]));co.location=(x,y,g+z);ahead=y+2.6;yaw=math.atan2(-(float(px(ahead))-x),2.6);yb=math.atan2(-(float(px(y-2.6))-x),-2.6);yaw+=((yb-yaw)%(2*math.pi))*back;co.rotation_euler=(math.radians(89+2.0*(1-back)),0,yaw)
    A,B=SUN[i],SUN[i+1];L=lambda a,b_:a+(b_-a)*e;sk.sun_elevation=math.radians(L(A[0],B[0]));sk.sun_rotation=math.radians(L(A[1],B[1]) if not(i==2 or i==4) else (A[1]+((B[1]-A[1]+540)%360-180)*e));wn['Background'].inputs[1].default_value=L(A[2],B[2])
    for q in FOG: q.inputs[0].default_value=(*[L(a,b_) for a,b_ in zip(A[3],B[3])],1);q.inputs[1].default_value=.6
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.05;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=2;r.use_persistent_data=True;sc.cycles.seed=1
r.resolution_x=W;r.resolution_y=H;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='JPEG';r.image_settings.quality=95
import time
if mode=='stops':
    for i in (map(int,sys.argv[6].split(',')) if len(sys.argv)>6 else range(6)): t=time.time();pose(3.5 if i==9 else min(i,4.99999));r.filepath=f'{out}{i}.jpg';bpy.ops.render.render(write_still=True);print('T',i,time.time()-t,flush=True)
else:
    import os
    F=int(sys.argv[6])
    for k in range(5*F+1):
        f=f'{out}{k:04d}.jpg'
        if os.path.exists(f): continue
        pose(min(k/F,4.99999));r.filepath=f;bpy.ops.render.render(write_still=True)
        print('F',k,flush=True)
