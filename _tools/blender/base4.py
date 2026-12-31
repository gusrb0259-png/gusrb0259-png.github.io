import bpy,math,sys,time
from mathutils import Vector
exec(open('/home/claude/work/b3d/r.py').read().split("\nfor n in sys.argv")[0])
from bpy_extras.object_utils import world_to_camera_view as w2c
FONT=sys.argv[1]
import os
P=os.environ.get('PAL','W'); OUT=f'/home/claude/work/b3d/{P}'; os.makedirs(OUT+'/fr',exist_ok=True)
INNER,STEP1,ON,ONIN='#2A93B4','#CFEAF3','#F47F63','#F68F75'
if P=='N':
    TEAL,DEEP,AQUA,FOAM,CORAL='#4E6E9E','#0E1424','#9DB8E0','#F2F5FA','#D9A441'
    INNER,STEP1,ON,ONIN='#5C7DB0','#D6E0EF','#0E1424','#26365C'
if P=='P':
    TEAL,DEEP,AQUA,FOAM,CORAL='#E5769B','#B24E73','#F9B7CC','#FFF8FA','#FFCF4D'
    INNER,STEP1,ON,ONIN='#F190AF','#FFE3EC','#D6406F','#E4628A'
if P=='C':
    TEAL,DEEP,AQUA,FOAM,CORAL='#A97E5D','#5E4334','#D9B795','#FFF8EF','#D9775F'
    INNER,STEP1,ON,ONIN='#BA8F6C','#F3E2CF','#C25F48','#D27A63'
_shoot=shoot
def shoot(name,*a,**k):
    _shoot(P+'/'+name,*a,**k)
def R(samples=110,floor=False):
    reset(); s=bpy.context.scene; s.cycles.samples=samples
    l=bpy.data.lights.new('r','AREA'); l.energy=240; l.size=2; l.color=(.7,.9,1); o=bpy.data.objects.new('r',l); o.location=(3,6,2)
    o.rotation_euler=(-Vector(o.location)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(o)
    if floor: bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.is_shadow_catcher=True
ST=lambda:mat('#DCE6EC',.18,1,0)
def text3d(txt,size,loc,m,par=None,ext=.06):
    bpy.ops.object.text_add(location=loc); o=bpy.context.object; d=o.data; d.body=txt; d.font=bpy.data.fonts.load(FONT)
    d.size=size; d.extrude=ext; d.bevel_depth=.014; d.bevel_resolution=3; d.align_x='CENTER'; d.align_y='CENTER'; d.materials.append(m)
    bpy.context.view_layer.update(); k=1.5/max(o.dimensions.x,1e-3); d.size*=k
    if par:o.parent=par
def cone(r1,r2,d,loc,m,rot=(0,0,0),par=None,v=48,bev=.03):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=d,location=loc,rotation=[math.radians(a) for a in rot]); return fin(m,bev,par)
def stamp(on=False):
    R(); e=emp((76,0,-14)); g=mat(FOAM,.3); t=mat(ON if on else TEAL)
    for i in range(22):
        a=i/22*2*math.pi; cyl(.21,.3,(1.3*math.cos(a),1.3*math.sin(a),0),t,.08,(0,0,0),e,32)
    cyl(1.32,.3,(0,0,0),t,.1,(0,0,0),e); tor(1.1,.055,(0,0,.16),g,(0,0,0),e); cyl(1.0,.08,(0,0,.16),mat(ONIN if on else INNER),.03,(0,0,0),e)
    try: text3d('출석',.8,(0,0,.2),g,e,.07)
    except Exception as x: print('FONT FAIL',x); tube([(-.42,-.02,.34),(-.1,-.36,.34),(.48,.34,.34)],.13,g,e)
    shoot('stamp_on' if on else 'stamp',460,460,3.5)
def medal():
    R(); e=emp((80,0,10)); G=mat(GOLD,.2,.9,.4); W=mat('#FFF9E8')
    for s in(-1,1): box((.52,1.1,.08),(s*.4,-1.0,-.12),mat(CORAL if s<0 else '#DB5F45'),.03,(0,0,s*14),e)
    cyl(1.15,.3,(0,0,0),G,.11,(0,0,0),e); tor(.99,.05,(0,0,.16),G,(0,0,0),e); cyl(.9,.1,(0,0,.15),mat('#3FA46B'),.04,(0,0,0),e)
    tube([(0,-.45,.26),(0,-.1,.26),(0,.12,.26)],.06,W,e)
    for s in(-1,1): sph((.34,.19,.09),(s*.27,.26,.28),W,e,(0,0,s*32))
    shoot('medal2',380,440,3.5,look=(0,0,-.35))
def dbell(e,sc=1):
    st=ST(); cyl(.17,2.2,(0,0,0),st,.03,(0,90,0),e)
    for x in(-.42,-.21,0,.21,.42): tor(.175,.03,(x,0,0),mat('#B9C8D1',.2,1,0),(0,90,0),e)
    for s in(-1,1):
        cyl(.8,.4,(s*1.0,0,0),mat(TEAL),.14,(0,90,0),e); cyl(.62,.32,(s*1.38,0,0),mat(DEEP),.12,(0,90,0),e)
        tor(.52,.05,(s*1.545,0,0),mat(CORAL),(0,90,0),e); cyl(.2,.2,(s*1.58,0,0),st,.05,(0,90,0),e); tor(.8,.03,(s*1.0,0,0),mat(AQUA,.2),(0,90,0),e)
def hero(frames):
    R(64); spin=emp((0,0,24)); e=emp((18,-28,0)); e.parent=spin; dbell(e)
    for (x,z,k) in[(-1.75,1.2,1),(1.9,-1.05,.7),(1.55,1.45,.5)]:
        for sc in[(.3*k,.06*k,.06*k),(.06*k,.06*k,.3*k)]: sph(sc,(x,-1,z),mat(GOLD,.25,.4))
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=4.4; o=bpy.data.objects.new('c',c); o.location=(0,-10,3)
    o.rotation_euler=(-Vector(o.location)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(o); s.camera=o; s.render.resolution_x=380; s.render.resolution_y=320
    for i in range(frames):
        spin.rotation_euler=(0,0,math.radians(24+i*180/frames)); s.render.filepath=f'{OUT}/fr/d{i:02d}.png'; bpy.ops.render.render(write_still=True)
    print('hero done',flush=True)
def pin():
    R(); c=mat(CORAL); sph((.5,.5,.5),(0,0,1.3),c); cone(.34,.02,.95,(0,0,.56),c,(180,0,0)); sph((.2,.14,.2),(0,-.42,1.42),mat('#FFFFFF',.2))
    shoot('pin',200,300,2.4,(0,-10,7),(0,0,.85))
def fire():
    reset()
    def f(sz,loc,c,tw):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=48,radius=1,location=loc); o=bpy.context.object
        for v in o.data.vertices:
            z=v.co.z; k=1
            if z>0: k=(1-z**1.7)/max((1-z*z)**.5,1e-3) if z<.9999 else 0
            v.co.x*=k; v.co.y*=k
            if z>0: v.co.z=z*1.75; v.co.x+=tw*math.sin(z*2.6)*z*.45
        o.scale=sz; return fin(mat(c,.35,0,.5,.0))
    f((.95,.75,.95),(0,0,0),'#F47F63',1); f((.6,.45,.62),(.02,-.5,-.25),GOLD,-1); f((.32,.25,.34),(0,-.88,-.46),'#FFF1C9',1)
    shoot('flame',220,270,3.1,(0,-10,1.2),(0,0,.38))
