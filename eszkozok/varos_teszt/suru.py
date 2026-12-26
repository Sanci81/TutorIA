import bpy, math, sys, random
from mathutils import Vector
S=bpy.context.scene
def tiszta():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
def anyag(nev,szin,rough=.5,metal=0,**k):
    m=bpy.data.materials.new(nev); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*szin,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def ramp(nt,fac,pts):
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(pts): e.new(.5)
    for x,(p,c) in zip(e,pts): x.position=p; x.color=(*c,1)
    nt.links.new(fac,r.inputs[0]); return r.outputs[0]
def koord(nt,sk=(1,1,1)):
    t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sk; nt.links.new(t.outputs['Object'],mp.inputs[0]); return mp.outputs[0]
def zaj(nt,v,scale,det=8,rough=.6,dist=0):
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist; nt.links.new(v,n.inputs['Vector']); return n.outputs[0]
def voro(nt,v,scale,ki='Distance'):
    n=nt.nodes.new('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=scale; nt.links.new(v,n.inputs['Vector']); return n.outputs[ki]
def bump(nt,b,h,ero=.3,tav=.02):
    n=nt.nodes.new('ShaderNodeBump'); n.inputs['Strength'].default_value=ero; n.inputs['Distance'].default_value=tav; nt.links.new(h,n.inputs['Height']); nt.links.new(n.outputs[0],b.inputs['Normal'])
def hex_(h): return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (1,3,5))
def anyagok(nev):
    if nev=='fa':
        m,nt,b=anyag('fa',(1,1,1),.55); v=koord(nt,(1,1,1)); w=nt.nodes.new('ShaderNodeTexWave'); w.wave_type='RINGS'; w.rings_direction='X'; w.inputs['Scale'].default_value=2.6; w.inputs['Distortion'].default_value=2.2; w.inputs['Detail'].default_value=3; w.inputs['Detail Scale'].default_value=1.1
        mp=koord(nt,(.35,1,1)); mv=nt.nodes[-1]; nt.links.new(mp,w.inputs['Vector'])
        for n in nt.nodes:
            if n.type=='MAPPING' and abs(n.inputs['Scale'].default_value[0]-.35)<.01: n.inputs['Location'].default_value=(0,.9,1.3)
        c=ramp(nt,w.outputs[1],[(0,hex_('#E2BE85')),(.55,hex_('#D3A566')),(.9,hex_('#A06D36'))])
        f=zaj(nt,koord(nt,(3,60,60)),2,6); mx=nt.nodes.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55; nt.links.new(c,mx.inputs[1]); nt.links.new(ramp(nt,f,[(.35,(.55,.42,.3)),(.6,(1,1,1))]),mx.inputs[2]); nt.links.new(mx.outputs[0],b.inputs['Base Color']); bump(nt,b,f,.25,.01)
    elif nev=='jeg':
        m,nt,b=anyag('jeg',(.86,.95,1),.09,0,IOR=1.31,Transmission_Weight=.86); v=koord(nt); c=ramp(nt,zaj(nt,v,3.2,9,.7,1.5),[(.42,(.7,.9,1)),(.62,(1,1,1))]); nt.links.new(c,b.inputs['Base Color']); r=ramp(nt,zaj(nt,v,2.4,8,.7),[(.45,(.05,.05,.05)),(.7,(.55,.55,.55))]); nt.links.new(r,b.inputs['Roughness']); t=ramp(nt,zaj(nt,v,2.1,7,.65,1),[(.45,(.95,.95,.95)),(.68,(.35,.35,.35))]); nt.links.new(t,b.inputs['Transmission Weight']); bump(nt,b,zaj(nt,v,4,5),.35,.03)
    elif nev=='parafa':
        m,nt,b=anyag('parafa',(1,1,1),.9); v=koord(nt); c=ramp(nt,voro(nt,v,15,'Color'),[(0,hex_('#8E5F35')),(.35,hex_('#B98653')),(.7,hex_('#CFA06C')),(1,hex_('#DDB784'))]); f=ramp(nt,zaj(nt,v,9,10,.75),[(.36,(.25,.16,.1)),(.46,(1,1,1))]); mx=nt.nodes.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.85; nt.links.new(c,mx.inputs[1]); nt.links.new(f,mx.inputs[2]); nt.links.new(mx.outputs[0],b.inputs['Base Color']); bump(nt,b,f,.7,.03)
    elif nev in('alu','vas','rez','olom'):
        sz={'alu':'#E6E9EE','vas':'#83888F','rez':'#D98757','olom':'#6C7180'}[nev]; ro={'alu':.28,'vas':.36,'rez':.22,'olom':.55}[nev]
        m,nt,b=anyag(nev,hex_(sz),ro,1); 
        if nev=='olom': f=zaj(nt,koord(nt),5,9,.7); bump(nt,b,f,.35,.04); nt.links.new(ramp(nt,f,[(.3,hex_('#4B4F5A')),(.7,hex_('#8D93A1'))]),b.inputs['Base Color'])
        elif nev=='vas': f=zaj(nt,koord(nt),7,10,.72); nt.links.new(ramp(nt,f,[(.35,hex_('#5D6167')),(.6,hex_('#9EA3AA'))]),b.inputs['Base Color']); bump(nt,b,f,.3,.03)
        else: f=zaj(nt,koord(nt,(1.5,90,90)),2,4); bump(nt,b,f,.12,.01); nt.links.new(ramp(nt,f,[(.3,(ro*.7,)*3),(.7,(ro*1.35,)*3)]),b.inputs['Roughness'])
    elif nev=='viasz':
        m,nt,b=anyag('viasz',hex_('#F1D88C'),.42,0,Subsurface_Weight=.6,Subsurface_Scale=.12); f=zaj(nt,koord(nt),4,5); bump(nt,b,f,.25,.04)
    elif nev=='ko':
        m,nt,b=anyag('ko',(1,1,1),.6); v=koord(nt); c=ramp(nt,voro(nt,v,19,'Color'),[(0,hex_('#3E3D40')),(.2,hex_('#6F6C6C')),(.45,hex_('#A8A29D')),(.7,hex_('#CFC8C2')),(1,hex_('#C99F8E'))]); nt.links.new(c,b.inputs['Base Color']); bump(nt,b,zaj(nt,v,16,8,.7),.35,.02)
    return m
def ob(mesh,mat,bev=0,seg=4,sima=True):
    o=bpy.context.object; o.data.materials.append(mat)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=seg
    if sima: bpy.ops.object.shade_smooth()
    return o
def feny():
    w=S.world or bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputWorld'); b=nt.nodes.new('ShaderNodeBackground'); g=nt.nodes.new('ShaderNodeTexGradient'); t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,math.pi/2,0); nt.links.new(t.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],g.inputs[0]); r=ramp(nt,g.outputs[0],[(0,(.85,.92,1)),(.5,(.75,.78,.8)),(1,(.35,.33,.3))]); nt.links.new(r,b.inputs[0]); b.inputs[1].default_value=.55; nt.links.new(b.outputs[0],o.inputs[0])
    for p,e,m in(((-3.2,-3.4,4.6),330,2.2),((4.2,-2.2,2.6),110,2.6),((1,4,4),170,3)):
        bpy.ops.object.light_add(type='AREA',location=p); l=bpy.context.object; l.data.energy=e; l.data.size=m; l.rotation_euler=(Vector((0,0,.4))-Vector(p)).to_track_quat('-Z','Y').to_euler()
def kam(c,sk,w,h,el=17):
    bpy.ops.object.camera_add(); k=bpy.context.object; k.data.type='ORTHO'; k.data.ortho_scale=sk; e=math.radians(el); c=Vector(c); k.location=c+Vector((0,-math.cos(e),math.sin(e)))*9; k.rotation_euler=(math.radians(90)-e,0,0); S.camera=k; S.render.resolution_x=w; S.render.resolution_y=h
def ki(f,minta=64):
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=minta; S.cycles.use_denoising=True; S.render.film_transparent=True; S.cycles.film_transparent_glass=True; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35; S.render.filepath='/tmp/w/bl/'+f; bpy.ops.render.render(write_still=True)
mit=sys.argv[1:]
for n in mit:
    tiszta(); feny()
    if n=='merleg':
        fem=anyagok('alu'); fh,_,_=anyag('feher',(.82,.84,.86),.32,0,Coat_Weight=.4); sot,_,_=anyag('sot',(.03,.035,.04),.3); lcd,_,lb=anyag('lcd',hex_('#BFD9B4'),.22); gomb,_,_=anyag('g',hex_('#2F7FD0'),.35)
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.36)); o=bpy.context.object; o.scale=(3.0,2.0,.62); bpy.ops.object.transform_apply(scale=True)
        for v in o.data.vertices:
            if v.co.z>0 and v.co.y<0: v.co.y+=.34
        ob(o,fh,.12,6)
        bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=.2,location=(0,.2,.75),vertices=64); ob(0,sot)
        bpy.ops.mesh.primitive_cylinder_add(radius=1.22,depth=.09,location=(0,.2,.87),vertices=128); o=ob(0,fem,.03,3); o.scale=(1.18,.86,1)
        a=math.atan2(.34,.62); 
        def lap(x,z,w,h,mat,t=.03,b=.02):
            bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(w,t,h); bpy.ops.object.transform_apply(scale=True); o.rotation_euler=(-a,0,0); o.location=(x,-1.0+(z-.05)*math.tan(a)-.005,z); return ob(o,mat,b,3)
        lap(-.12,.36,1.62,.42,sot,.05,.04); lap(-.12,.36,1.48,.31,lcd,.09,.02); lap(1.12,.36,.26,.2,gomb,.07,.05); lap(-1.2,.36,.26,.2,sot,.07,.05)
        for x in(-1.2,1.2): bpy.ops.mesh.primitive_cylinder_add(radius=.14,depth=.08,location=(x,-.75,.03)); ob(0,sot)
        kam((0,.05,.47),3.3,720,350); ki(n+'.png',96)
    elif n=='pohar':
        g,nt,b=anyag('uveg',(.93,.98,1),.02,0,IOR=1.45,Transmission_Weight=1); R=1.; H=2.75; t=.045
        pr=[(0,0),(.86,0),(.96,.03),(1,.13),(1,H-.05),(1.035,H),(1.0,H+.02),(1-t,H-.05),(1-t,.17),(.86,.09),(0,.08)]
        n_=128; vs=[];fs=[]
        for i in range(n_):
            for r,z in pr: an=2*math.pi*i/n_; vs.append((r*math.cos(an),r*math.sin(an),z))
        k=len(pr)
        for i in range(n_):
            for j in range(k-1): fs.append((i*k+j,((i+1)%n_)*k+j,((i+1)%n_)*k+j+1,i*k+j+1))
        me=bpy.data.meshes.new('p'); me.from_pydata(vs,[],fs); me.validate(); me.update(); o=bpy.data.objects.new('p',me); S.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True); ob(o,g); 
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
        kam((0,0,1.4),3.4,480,680,8); ki(n+'.png',128)
    else:
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.5)); o=ob(0,anyagok(n),.035 if n!='jeg' else .07,5); o.rotation_euler=(0,0,math.radians(24))
        if n in('ko','parafa','jeg','olom','viasz'):
            s=o.modifiers.new('s','SUBSURF'); s.subdivision_type='SIMPLE'; s.levels=s.render_levels=6; t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=.28; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength={'ko':.07,'jeg':.06,'parafa':.04,'olom':.035,'viasz':.03}[n]; d.mid_level=.5
        kam((0,0,.5),1.62,300,300); ki('k_'+n+'.png',80)
