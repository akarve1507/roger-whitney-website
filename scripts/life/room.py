import bpy,math,random,sys
from mathutils import Vector
which,out,W,H,S=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
random.seed(4);bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(name,col,rough=.6,metal=0,trans=0,ior=1.45,bump=None,noise=None,alpha=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Transmission Weight'].default_value=trans;b.inputs['IOR'].default_value=ior
    if noise:
        sx,sy,sz,c2,det=noise;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,sz);t=n.new('ShaderNodeTexNoise');t.inputs['Detail'].default_value=det;t.inputs['Scale'].default_value=1;t.inputs['Distortion'].default_value=.6;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*col,1);r.color_ramp.elements[1].color=(*c2,1);r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.66
        l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector']);l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
        if bump: bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def box(x,y,z,sx,sy,sz,m,bev=.004,rz=0,ry=0,rx=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(rx,ry,rz));o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;bpy.ops.object.shade_smooth()
    o.data.materials.append(m);return o
def lathe(prof,x,y,z,m,seg=72):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,h in prof: v.append((r*math.cos(a),r*math.sin(a),h))
    for i in range(seg):
        for j in range(n-1): a=i*n+j;b=((i+1)%seg)*n+j;f.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('l',me);sc.collection.objects.link(o);o.location=(x,y,z);me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    return o
wood=mat('wood',(.17,.085,.04),.42,noise=(1.2,14,14,(.34,.19,.1),8),bump=.25);frame=mat('frame',(.62,.6,.55),.5);wall=mat('wall',(.5,.47,.42),.9,noise=(9,9,9,(.56,.53,.47),6),bump=.3)
def clear(name,col,ior):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();g=n.new('ShaderNodeBsdfGlass');g.inputs['Color'].default_value=(*col,1);g.inputs['Roughness'].default_value=0;g.inputs['IOR'].default_value=ior;t=n.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(*col,1);p=n.new('ShaderNodeLightPath');q=n.new('ShaderNodeMath');q.operation='MAXIMUM';l.new(p.outputs['Is Shadow Ray'],q.inputs[0]);l.new(p.outputs['Is Diffuse Ray'],q.inputs[1]);x=n.new('ShaderNodeMixShader');o=n.new('ShaderNodeOutputMaterial');l.new(q.outputs[0],x.inputs[0]);l.new(g.outputs[0],x.inputs[1]);l.new(t.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0]);return m
glass=clear('glass',(.97,.99,.985),1.45);steel=mat('steel',(.62,.5,.32),.28,metal=1);paper=mat('paper',(.86,.8,.68),.85,noise=(2,2,240,(.74,.68,.56),2));cork=mat('cork',(.42,.27,.15),.85,noise=(60,60,60,(.6,.42,.26),4))
stone=[mat('s%d'%i,c,.8,noise=(22,22,22,tuple(min(1,k*1.7) for k in c),7),bump=.6) for i,c in enumerate([(.16,.16,.16),(.26,.24,.21),(.11,.13,.15)])]
def jar(x,y,cols,h=.27,r=.085,liq=(.9,.6,.5),lid='steel'):
    t=.005;prof=[(0,0),(r*.86,0),(r,.012),(r,h*.76),(r*.94,h*.83),(r*.78,h*.89),(r*.78,h),(r*.78-t,h),(r*.78-t,h*.885),(r*.94-t,h*.82),(r-t,h*.75),(r-t,.017),(r*.84,.009),(0,.009)]
    lathe(prof,x,y,0,glass);top=h*.72
    brine=clear('br',tuple(.55+.45*k for k in liq),1.08);lathe([(0,.0095),(r-t-.0006,.0095+.006),(r-t-.0006,top),(0,top)],x,y,0,brine)
    ms=[mat('p%d'%i,c,.45) for i,c in enumerate(cols)]
    from mathutils import Matrix,Euler
    for m in ms:
        v=[];fc=[]
        for i in range(620//len(ms)):
            a=random.random()*6.283;q=(r-t-.012)*random.random()**.38;z=.016+random.random()*(top-.03);s9=random.choice([(.034,.012,.005),(.026,.018,.004),(.04,.008,.006),(.02,.02,.004)])
            M=Matrix.Translation((q*math.cos(a),q*math.sin(a),z))@Euler((random.gauss(0,.45),random.gauss(0,.45),a+1.57+random.gauss(0,.35))).to_matrix().to_4x4();k=len(v)
            for X in(-.5,.5):
                for Y in(-.5,.5):
                    for Z in(-.5,.5): v.append(tuple(M@Vector((X*s9[0],Y*s9[1],Z*s9[2]))))
            fc+=[(k,k+1,k+3,k+2),(k+4,k+6,k+7,k+5),(k,k+4,k+5,k+1),(k+2,k+3,k+7,k+6),(k,k+2,k+6,k+4),(k+1,k+5,k+7,k+3)]
        me=bpy.data.meshes.new('p');me.from_pydata(v,[],fc);me.update();o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);o.location=(x,y,0);me.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=.0014;b.segments=2
    if lid=='cork': lathe([(0,h-.022),(r*.74,h-.022),(r*.8,h+.024),(r*.77,h+.03),(0,h+.03)],x,y,0,cork)
    else:
        lathe([(0,h+.012),(r*.8,h+.012),(r*.845,h+.006),(r*.845,h-.026),(r*.8,h-.026)],x,y,0,steel)
def book(x,y,z,w,d,t,c,rz):
    cv=mat('c',c,.62,noise=(160,160,160,tuple(k*.8 for k in c),2),bump=.15);e=.004
    R=lambda dx,dy:(x+dx*math.cos(rz)-dy*math.sin(rz),y+dx*math.sin(rz)+dy*math.cos(rz))
    for zz in(z+e/2,z+t-e/2): box(x,y,zz,w,d,e,cv,.0016,rz)
    px,py=R(0,-d/2+.002);box(px,py,z+t/2,w,.006,t,cv,.0028,rz)
    px,py=R(0,.004);box(px,py,z+t/2,w-.012,d-.012,t-2*e-.0004,paper,0,rz)
    px,py=R(-w*.18,-d/2-.0012);box(px,py,z+t/2,w*.34,.001,t*.16,mat('g',(.75,.6,.32),.35,metal=.7),0,rz)
def pebble(x,y,z,sx,sy,sz,m,rz):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1,location=(x,y,z),rotation=(random.gauss(0,.08),random.gauss(0,.08),rz));o=bpy.context.object;t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=1.3;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.32;o.scale=(sx,sy,sz);bpy.ops.object.shade_smooth();o.data.materials.append(m)
def cup(x,y,z=0):
    ce=mat('ce',(.82,.8,.74),.25,noise=(70,70,70,(.6,.55,.47),5));r=.042;h=.085;lathe([(0,0),(r*.7,0),(r*.92,.01),(r,h*.5),(r,h),(r-.004,h),(r-.004,h*.5),(r*.9-.004,.014),(0,.01)],x,y,z,ce);lathe([(0,h*.82),(r-.0045,h*.82)],x,y,z,mat('tea',(.12,.035,.008),.05))
beet=[(.28,.01,.05),(.4,.02,.09),(.2,.005,.05)];car=[(.85,.25,.03),(.9,.36,.06),(.8,.2,.02),(.75,.6,.3)];cab=[(.62,.68,.3),(.75,.78,.45),(.45,.55,.18),(.8,.8,.6),(.7,.1,.03)]
def sill(front=.62): box(0,-front/2+.18,-.03,4.4,front+.36,.06,wood,.008)
def cap(x,y,z,rz,k=1.):
    cl=mat('cloth',(.012,.013,.02),.82,noise=(300,300,300,(.03,.032,.045),2),bump=.2);gold=mat('gold',(.62,.40,.10),.42,metal=.5)
    lathe([(0,.0),(.078*k,.0),(.083*k,.004),(.088*k,.05*k),(.07*k,.062*k),(0,.064*k)],x,y,z,cl)
    b=box(x,y,z+.066*k,.235*k,.235*k,.007,cl,.002,rz,.05,-.10);lathe([(0,0),(.008,.001),(.008,.005),(0,.008)],x,y,z+.071*k,cl)
    import mathutils
    ax=x-.112*k*math.cos(rz)+.06*k*math.sin(rz);ay=y-.112*k*math.sin(rz)-.09*k*math.cos(rz)
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=.0022;sp=cu.splines.new('BEZIER');pts=[(x,y,z+.078*k),((x+ax)/2,(y+ay)/2,z+.080*k),(ax,ay-.012,z+.073*k),(ax-.004,ay-.024,z+.03*k)];sp.bezier_points.add(3)
    for p,q in zip(sp.bezier_points,pts): p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('t',cu);sc.collection.objects.link(o);cu.materials.append(gold)
    lathe([(0,.0),(.0095,.0),(.0075,.03),(.004,.036),(.0055,.041),(0,.045)],ax-.004,ay-.024,z+.001,gold)
def jot(x,y,rz,k=1.):
    cv=mat('jc',(.05,.12,.13),.5);pp=mat('jp',(.86,.85,.80),.8);ink=mat('ji',(.10,.13,.22),.7);R=lambda dx,dy:(x+dx*math.cos(rz)-dy*math.sin(rz),y+dx*math.sin(rz)+dy*math.cos(rz))
    box(x,y,.0025,.30*k,.21*k,.005,cv,.002,rz)
    for s_ in(-1,1):
        px,py=R(s_*.0725*k,0);box(px,py,.010,.142*k,.198*k,.010,pp,.003,rz,s_*.03)
        for i in range(8):
            px,py=R(s_*.0725*k-(.012*k if i in(3,7) else 0),(.072-.019*i)*k);box(px,py,.0162+.0003,(.108-(.026 if i in(3,7) else 0))*k,.0022*k,.0006,ink,0,rz,s_*.03)
    import mathutils
    a=mathutils.Vector((*R(.02*k,-.085*k),.026));b=mathutils.Vector((*R(.135*k,.045*k),.026));d=b-a
    bpy.ops.mesh.primitive_cylinder_add(radius=.0052,depth=d.length,location=(a+b)/2,rotation=d.to_track_quat('Z','Y').to_euler());o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(mat('jn',(.35,.05,.03),.25))
    bpy.ops.mesh.primitive_cone_add(radius1=.0052,radius2=.0008,depth=.018,location=a-d.normalized()*.009,rotation=(-d).to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(steel)
def objects():
    jot(*((.205,-.33,-.10,.74) if tall else (.36,-.33,-.12,1.)))
    if tall: cap(-.22,-.30,0,.35,.82)
    else: cap(-.055,-.03,0,.4)
    if tall:
        jar(-.30,.06,beet,liq=(.75,.12,.2));jar(-.10,.10,car,h=.235,liq=(.97,.75,.45),lid='cork');z=0
        for w,d,t,c,r in[(.29,.215,.036,(.05,.1,.11),.05),(.275,.2,.028,(.32,.07,.04),-.06),(.26,.19,.042,(.55,.47,.32),.1)]: book(.26,.02,z,w,d,t,c,r);z+=t+.0004
        cup(.27,.0,z)
        for x,y,zz,a,b,c,m,r in[(.02,-.3,.026,.075,.06,.027,0,.3),(.025,-.298,.073,.056,.046,.021,1,1.2),(.018,-.3,.111,.042,.034,.018,2,.2),(.022,-.3,.143,.026,.022,.014,1,2)]: pebble(x,y,zz,a,b,c,stone[m],r)
        return
    jar(-.80,.0,beet,liq=(.75,.12,.2));jar(-.585,.05,car,h=.235,liq=(.97,.75,.45),lid='cork');jar(-.40,-.02,cab,h=.2,r=.075,liq=(.9,.92,.7))
    z=0
    for w,d,t,c,r in[(.30,.215,.036,(.05,.1,.11),.05),(.285,.2,.028,(.32,.07,.04),-.06),(.27,.19,.042,(.55,.47,.32),.1),(.25,.175,.024,(.08,.13,.2),-.02)]: book(.70,.0,z,w,d,t,c,r);z+=t+.0004
    cup(.70,.0,z)
    for x,y,zz,a,b,c,m,r in[(.27,.02,.026,.075,.06,.027,0,.3),(.275,.022,.073,.056,.046,.021,1,1.2),(.268,.02,.111,.042,.034,.018,2,.2),(.272,.02,.143,.026,.022,.014,1,2)]: pebble(x,y,zz,a,b,c,stone[m],r)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
def look(p,t,lens,fs=None,foc=None):
    co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();cam.lens=lens
    if fs: cam.dof.use_dof=True;cam.dof.aperture_fstop=fs;cam.dof.focus_distance=foc
def light(kind,loc,to,e,col,size=1,sy=None):
    d=bpy.data.lights.new('l',kind);d.energy=e;d.color=col;o=bpy.data.objects.new('l',d);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if kind=='AREA': d.size=size;o.visible_camera=False;d.shape='RECTANGLE';d.size_y=sy or size
    if kind=='SUN': d.angle=.012
    if kind=='SPOT': d.spot_size=2.2;d.spot_blend=1;d.shadow_soft_size=.06
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
night=which.endswith('night');tall='tall' in which
if which.startswith('room'):
    sill(1.5 if tall else .62);objects();wy=.42;hw=.52 if tall else 1.12;zt=1.42 if tall else 1.12
    for s in(-1,1): box(s*(hw+1.05),wy+.05,1.0,2.0,.12,3.4,wall,0)
    box(0,wy+.05,zt+.75,2*hw+.1,.12,1.4,wall,0);box(0,wy+.05,-1.0,6,.12,1.9,wall,0)
    for s in(-1,1): box(s*hw,wy,zt/2-.01,.07,.094,zt+.08,frame,.006)
    box(0,wy,zt+.02,2*hw+.07,.1,.07,frame,.006);box(0,wy,.02,2*hw+.07,.1,.05,frame,.006)
    for x in((0,) if tall else (-hw/3,hw/3)): box(x,wy,zt/2-.01,.032,.05,zt,frame,.005)
    look((0,-2.5,.72),(0,.2,.5),40) if tall else look((0,-2.3,.58),(0,.2,.43),36);cam.sensor_fit='VERTICAL' if tall else 'AUTO';sc.render.film_transparent=True;sc.cycles.film_transparent_glass=True
    if night: bg.inputs[0].default_value=(.05,.09,.2,1);bg.inputs[1].default_value=.6;light('SPOT',(1.05,-.9,1.7),(.1,0,0),95,(1,.62,.3));light('AREA',(-1,-3,2.5),(0,0,.4),16,(1,.7,.45),2)
    else: bg.inputs[0].default_value=(.62,.78,1,1);bg.inputs[1].default_value=.8;light('SUN',(2.3,3.6,2.0),(0,0,0),6.5,(1,.83,.62));light('AREA',(0,-3,2.2),(0,0,.4),42,(1,.93,.85),3)
elif which=='jars':
    sill(1.4);jar(-.13,.02,beet,liq=(.75,.12,.2));jar(.09,.09,car,h=.235,liq=(.97,.75,.45),lid='cork');jar(.25,-.03,cab,h=.2,r=.075,liq=(.9,.92,.7));box(0,1.6,.6,6,.05,4,mat('b',(.12,.15,.15),.95),0);bg.inputs[0].default_value=(.4,.5,.6,1);bg.inputs[1].default_value=.25
    light('AREA',(-1.3,.9,.9),(0,0,.1),46,(1,.86,.68),.8);light('AREA',(1.4,-.6,.9),(0,0,.1),6,(.7,.85,1),1);look((.02,-1.05,.3),(.05,.02,.115),62,2.8,1.02)
elif which=='books':
    sill(1.4);z=0
    for w_,d,t,c,r in[(.30,.215,.036,(.05,.1,.11),.12),(.285,.2,.028,(.32,.07,.04),-.05),(.27,.19,.042,(.55,.47,.32),.2),(.25,.175,.024,(.08,.13,.2),.02),(.235,.165,.03,(.16,.17,.1),.25)]: book(-.06,.05,z,w_,d,t,c,r);z+=t+.0004
    cup(.22,-.02);box(0,1.6,.6,6,.05,4,mat('b',(.2,.16,.12),.95),0);bg.inputs[0].default_value=(.4,.5,.6,1);bg.inputs[1].default_value=.2;light('AREA',(1.2,.8,.8),(0,0,.1),40,(1,.84,.62),.6);light('AREA',(-1.3,-.7,.8),(0,0,.1),5,(.7,.85,1),1);look((-.05,-1.0,.36),(.05,.03,.09),60,2.8,1.02)
elif which=='cap':
    sill(1.4);z=0
    for w_,d,t,c,r in[(.30,.215,.03,(.09,.1,.1),.10),(.285,.2,.036,(.42,.36,.25),-.06)]: book(-.06,.05,z,w_,d,t,c,r);z+=t+.0004
    cap(-.05,.04,z,.45,1.05);box(0,1.6,.6,6,.05,4,mat('b',(.10,.14,.17),.95),0);bg.inputs[0].default_value=(.4,.5,.6,1);bg.inputs[1].default_value=.3;light('AREA',(-1.2,.8,.9),(0,0,.1),48,(1,.86,.68),.6);light('AREA',(1.3,-.8,.9),(0,0,.1),11,(.7,.85,1),1);look((-.02,-1.0,.40),(.06,.03,.10),58,2.8,1.05)
elif which=='desk':
    box(0,0,-.03,3,3,.06,wood,0);cup(.80,.36);bg.inputs[0].default_value=(.62,.78,1,1);bg.inputs[1].default_value=.5
    for x,y,zz,a,b_,c,m,r in[(-.79,-.36,.026,.075,.06,.027,0,.3),(-.785,-.358,.073,.056,.046,.021,1,1.2),(-.79,-.36,.111,.042,.034,.018,2,.2)]: pebble(x,y,zz,a,b_,c,stone[m],r)
    light('SUN',(-3,3.4,2.6),(0,0,0),5,(1,.86,.68))
    for x in(-1.7,-1.05,-.4,.25): box(x,2.2,1.4,.05,.05,3.4,frame,0)
    box(0,2.2,1.55,5,.05,.05,frame,0);look((0,0,2.25),(0,0.001,0),40)
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.cycles.max_bounces=14;sc.cycles.transmission_bounces=12;sc.cycles.caustics_refractive=False;sc.cycles.sample_clamp_indirect=4
r.resolution_x=W;r.resolution_y=H;r.filepath=out;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA' if which.startswith('room') else 'RGB'
bpy.ops.render.render(write_still=True)
