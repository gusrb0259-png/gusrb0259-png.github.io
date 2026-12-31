import bpy,math,sys,time
from mathutils import Vector
def hexc(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)]
    return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=72
    s.cycles.use_denoising=True; s.cycles.max_bounces=6
    s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    s.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(.82,.92,1,1); bg.inputs[1].default_value=.55
    for loc,e,size,col in[((-4,-5,6),420,4,(1,.97,.93)),((5,-3,3),170,3,(.75,.92,1)),((1,5,5),330,3,(1,1,1))]:
        l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col
        o=bpy.data.objects.new('a',l); o.location=loc; s.collection.objects.link(o)
        o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def mat(c,rough=.28,metal=0,coat=.6,sss=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value=hexc(c); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.08
    if sss: p.inputs['Subsurface Weight'].default_value=sss
    return m
def fin(m,bev=0,par=None,sub=0):
    o=bpy.context.object; o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=6
    if sub: o.modifiers.new('s','SUBSURF').render_levels=sub
    for p in o.data.polygons: p.use_smooth=True
    if par: o.parent=par
    return o
def emp(rot=(0,0,0),loc=(0,0,0)):
    o=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(o); o.rotation_euler=[math.radians(r) for r in rot]; o.location=loc; return o
def cyl(r,d,loc,m,bev=.05,rot=(0,0,0),par=None,v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,vertices=v,location=loc,rotation=[math.radians(a) for a in rot]); return fin(m,bev,par)
def box(sz,loc,m,bev=.08,rot=(0,0,0),par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=[math.radians(a) for a in rot]); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(m,bev,par)
def sph(sz,loc,m,par=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1,location=loc,rotation=[math.radians(a) for a in rot]); o=bpy.context.object; o.scale=sz; return fin(m,0,par)
def tor(R,r,loc,m,rot=(0,0,0),par=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=32,location=loc,rotation=[math.radians(a) for a in rot]); return fin(m,0,par)
def tube(pts,r,m,par=None):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=10; c.use_fill_caps=True
    sp=c.splines.new('POLY'); sp.points.add(len(pts)-1)
    for q,p in zip(sp.points,pts): q.co=(*p,1)
    sp.use_smooth=True; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); c.materials.append(m)
    if par:o.parent=par
    for e in(pts[0],pts[-1]): sph((r,r,r),e,m,par)
    return o
def shoot(name,w,h,scale,cam=(0,-10,3),look=(0,0,0)):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=scale; o=bpy.data.objects.new('c',c); o.location=cam
    o.rotation_euler=(Vector(look)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(o); s.camera=o
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.filepath=f'/home/claude/work/b3d/{name}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print(name,round(time.time()-t,1),flush=True)
TEAL,DEEP,AQUA,FOAM,CORAL,GOLD='#1D7F9E','#0E4563','#7FD0E6','#F1F8FB','#F47F63','#F3B63C'
def dumbbell():
    reset(); e=emp((18,-28,24)); st=mat('#DCE6EC',.18,1,0)
    cyl(.17,2.2,(0,0,0),st,.03,(0,90,0),e); 
    for x in(-.35,.35): tor(.18,.035,(x,0,0),mat('#B9C8D1',.2,1,0),(0,90,0),e)
    for s in(-1,1):
        cyl(.78,.42,(s*1.0,0,0),mat(TEAL),.13,(0,90,0),e); cyl(.6,.34,(s*1.4,0,0),mat(DEEP),.12,(0,90,0),e)
        tor(.5,.055,(s*1.575,0,0),mat(CORAL),(0,90,0),e); cyl(.2,.2,(s*1.6,0,0),st,.05,(0,90,0),e)
    shoot('dumbbell',640,520,4.0)
def stamp():
    reset(); e=emp((78,0,-16)); g=mat(FOAM,.3)
    cyl(1.3,.34,(0,0,0),mat(TEAL),.12,(0,0,0),e); tor(1.14,.09,(0,0,.17),g,(0,0,0),e); cyl(.95,.1,(0,0,.17),mat('#2C98B9'),.04,(0,0,0),e)
    tube([(-.42,-.02,.34),(-.1,-.36,.34),(.48,.34,.34)],.13,g,e); shoot('stamp',420,420,3.0)
def flame():
    reset()
    def f(sz,loc,c,tw):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=48,radius=1,location=loc); o=bpy.context.object
        for v in o.data.vertices:
            z=v.co.z; k=1
            if z>0: k=(1-z**1.7)/max((1-z*z)**.5,1e-3) if z<.9999 else 0
            v.co.x*=k; v.co.y*=k
            if z>0: v.co.z=z*1.75; v.co.x+=tw*math.sin(z*2.6)*z*.45
        o.scale=sz; return fin(mat(c,.35,0,.5,.0))
    f((.95,.75,.95),(0,0,0),CORAL,1); f((.6,.45,.62),(.02,-.5,-.25),GOLD,-1); f((.32,.25,.34),(0,-.88,-.46),'#FFF1C9',1)
    shoot('flame',360,440,3.1,(0,-10,1.2),(0,0,.38))
def ring():
    reset(); e=emp((70,0,-14)); P=lambda a,b,z:[(math.sin(t)*1.05,math.cos(t)*1.05,z) for t in[a+(b-a)*i/90 for i in range(91)]]
    tor(1.05,.2,(0,0,0),mat('#D5EBF3',.4),(0,0,0),e); tube(P(0,2*math.pi*.82,.05),.235,mat(TEAL),e); shoot('ring',360,360,3.0)
def steps():
    reset(); e=emp((0,0,-32))
    for i,(h,c) in enumerate([(.55,'#CFEAF3'),(1.15,AQUA),(1.8,TEAL)]): box((1.15,1.3,h),(-1.2+i*1.2,0,h/2),mat(c,.35),.13,(0,0,0),e)
    cyl(.045,1.3,(1.35,0,2.4),mat('#E7EEF2',.2,1,0),.01,(0,0,0),e); box((.68,.07,.42),(1.72,0,2.82),mat(CORAL),.05,(0,0,0),e); sph((.1,)*3,(1.35,0,3.08),mat(GOLD,.2,.6),e)
    sph((.3,)*3,(0,-.1,1.45),mat(DEEP),e); tor(.42,.045,(0,-.1,1.17),mat(FOAM),(0,0,0),e)
    shoot('steps',900,640,5.6,(0,-10,5),(0,0,1.25))
def cat():
    reset(); e=emp((0,0,-28)); w=mat('#F4A65E',.5,0,.2); o=mat('#D97B32',.5,0,.2); cr=mat('#FFF1DC',.55,0,.15); k=mat('#2B2430',.12,0,1); pk=mat('#F29C96',.5); c=mat(TEAL)
    sph((.78,.62,.8),(0,.1,.72),w,e); sph((.88,.74,.74),(0,-.12,1.85),w,e); sph((.36,.26,.24),(0,-.68,1.66),cr,e); sph((.5,.3,.5),(0,-.32,.72),cr,e)
    for s in(-1,1):
        bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.3,radius2=.04,depth=.55,location=(s*.52,-.05,2.5),rotation=(0,math.radians(s*20),0)); fin(o if s<0 else w,.05,e)
        bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.17,radius2=.02,depth=.36,location=(s*.52,-.24,2.46),rotation=(math.radians(6),math.radians(s*20),0)); fin(pk,.02,e)
        sph((.105,.06,.135),(s*.33,-.8,1.88),k,e); sph((.035,.03,.04),(s*.33-.03,-.86,1.94),mat('#FFFFFF',.1),e); sph((.13,.05,.08),(s*.56,-.68,1.68),pk,e)
        sph((.24,.32,.2),(s*.33,-.5,.16),cr,e); sph((.17,.2,.32),(s*.4,-.45,.75),w,e,(25,0,s*-10))
        sph((.13,.07,.2),(s*.1+.28,-.62,.98),c,e,(0,s*-24,0))
    tor(.58,.11,(0,-.02,1.2),c,(0,0,0),e); sph((.07,.05,.05),(0,-.94,1.76),pk,e)
    for x in(-.2,0,.2): sph((.06,.34,.1),(x,-.42,2.5-abs(x)*.25),o,e,(38,0,0))
    tube([(.6+.55*math.sin(t*1.5),.45+.1*t,.35+.62*t) for t in[i/20*2 for i in range(21)]],.13,o,e)
    shoot('cat',480,600,3.6,(0,-10,2.6),(0,0,1.45))
def medal():
    reset(); e=emp((80,0,14)); G=mat(GOLD,.22,.85,.4)
    cyl(1.15,.3,(0,0,0),G,.11,(0,0,0),e); cyl(.88,.1,(0,0,.15),mat('#3FA46B'),.04,(0,0,0),e); tube([(0,-.45,.26),(0,-.1,.26),(0,.12,.26)],.06,mat('#FFF9E8'),e)
    for s in(-1,1): sph((.34,.19,.09),(s*.27,.26,.28),mat('#FFF9E8'),e,(0,0,s*32))
    shoot('medal',320,320,2.7)
for n in sys.argv[1:]: globals()[n]()
