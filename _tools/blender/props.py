import sys,os
A=sys.argv[:]; sys.argv=['x','/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc']
exec(open('/home/claude/work/b3d/base4.py').read())
def journey():
    R(100); X=[(-3,-2,.8,STEP1),(-2,.5,1.4,AQUA),(.5,3,2.0,TEAL)]; F=lambda c:mat(c,.4,0,.3)
    for a,b,h,c in X:
        box((b-a-.07,1.5,h),((a+b)/2,0,h/2),mat(c,.45,0,.25),.1); box((b-a-.2,.05,.07),((a+b)/2,-.76,h-.14),mat(FOAM,.35),.02)
        for k in range(int((b-a)/.5)): cyl(.06,.03,(a+.25+k*.5,-.5,h+.01),mat(FOAM,.3),.01,v=24)
    # 1단계 새싹 화분
    x,z=-2.72,.8; cone(.13,.17,.24,(x,.3,z+.12),F('#D98C5F'),v=40); tube([(x,.3,z+.22),(x,.3,z+.42)],.022,F('#4FA86A'))
    for s in(-1,1): sph((.13,.05,.065),(x+s*.11,.28,z+.45),F('#5CC07C'),None,(0,s*-28,0))
    # 2단계 덤벨
    d=emp((0,-24,18),(-1.5,.3,1.68)); st=ST(); cyl(.05,.75,(0,0,0),st,.01,(0,90,0),d)
    for s in(-1,1): cyl(.24,.14,(s*.32,0,0),mat(DEEP),.05,(0,90,0),d); cyl(.17,.1,(s*.44,0,0),mat(CORAL),.04,(0,90,0),d)
    # 3단계 트로피 + 깃발
    G=mat(GOLD,.2,.85,.4); x,z=1.0,2.0; cyl(.2,.1,(x,.3,z+.05),mat(DEEP),.03); cyl(.045,.2,(x,.3,z+.18),G,.01); cone(.1,.23,.34,(x,.3,z+.42),G,v=48); 
    for s in(-1,1): tor(.1,.026,(x+s*.23,.3,z+.45),G,(90,0,0))
    cyl(.035,1.0,(2.75,.3,z+.5),ST(),.01); box((.55,.05,.34),(2.46,.3,z+.8),mat(CORAL),.04); sph((.08,)*3,(2.75,.3,z+1.02),G)
    shoot('journey',1040,620,7.0,(0,-10,6.0),(0,0,1.38)); s=bpy.context.scene
    if P=='W':
        for p in[(-3,-.77,0),(3,-.77,0),(-2.5,-.2,.8),(-.75,-.2,1.4),(1.75,-.2,2.0),(-2.5,-.77,.3),(-.75,-.77,.6),(1.75,-.77,.9)]: print('PT',p,[round(v,4) for v in w2c(s,s.camera,Vector(p))[:2]],flush=True)
def ring():
    for i in range(21):
        R(40); e=emp((72,0,-10)); f=i/20; tor(1.05,.21,(0,0,0),mat(STEP1,.4),(0,0,0),e)
        tor(1.05,.13,(0,0,.1),mat(FOAM,.4),(0,0,0),e)
        if f>=1: tor(1.05,.25,(0,0,.05),mat(TEAL),(0,0,0),e)
        elif f>0: tube([(math.sin(t)*1.05,math.cos(t)*1.05,.05) for t in[2*math.pi*f*j/120 for j in range(121)]],.25,mat(TEAL),e)
        os.makedirs(OUT+'/ring',exist_ok=True); shoot(f'ring/{i:02d}',170,170,2.75)
def person():
    R(80); e=emp((0,0,-14)); H=mat('#5A3B2E' if P!='N' else '#22252F',.45,0,.3); K=mat('#FFD9BF',.5,0,.15); B=mat(TEAL)
    sph((.95,.55,.62),(0,.02,.3),B,e); box((1.6,.9,.5),(0,.02,.02),B,.22,(0,0,0),e); cyl(.2,.4,(0,0,.98),K,.03,(0,0,0),e); tor(.3,.07,(0,-.02,.88),mat(FOAM),(12,0,0),e)
    sph((.55,.5,.58),(0,0,1.6),K,e); sph((.6,.54,.5),(0,.12,1.82),H,e); sph((.34,.16,.16),(-.2,-.36,2.02),H,e,(0,20,0)); sph((.3,.16,.15),(.28,-.34,2.02),H,e,(0,-26,0))
    if P!='N':
        sph((.24,.22,.24),(0,.2,2.4),H,e); tor(.13,.05,(0,.18,2.24),mat(CORAL),(0,0,0),e)
        for s in(-1,1): sph((.13,.2,.42),(s*.53,-.02,1.52),H,e,(0,s*-6,0))
    for s in(-1,1): sph((.055,.04,.075),(s*.2,-.47,1.56),mat('#2B2024',.1),e); sph((.08,.03,.045),(s*.33,-.42,1.42),mat('#FF9D94',.5),e); sph((.09,.1,.12),(s*.55,.02,1.58),K,e)
    tube([(-.09,-.5,1.38),(0,-.51,1.34),(.09,-.5,1.38)],.02,mat('#8A4038'),e)
    shoot('t_me',200,200,2.95,(0,-10,2.4),(0,0,1.22))
def tabs():
    R(80); e=emp((0,0,-32)); box((1.5,1.3,1.0),(0,0,.5),mat(FOAM,.35),.08,par=e); cone(1.38,.02,.9,(0,0,1.42),mat(TEAL),(0,0,45),e,4,.06)
    box((.44,.1,.64),(-.2,-.66,.32),mat(CORAL),.04,par=e); sph((.04,)*3,(-.06,-.74,.32),mat(GOLD,.2,.8),e); box((.34,.1,.34),(.42,-.66,.56),mat(AQUA),.03,par=e); box((.26,.26,.5),(.42,.3,1.7),mat(DEEP),.03,par=e); shoot('t_home',200,200,3.0,(0,-10,4.5),(0,0,.95))
    R(80); e=emp((14,-30,20)); dbell(e); shoot('t_ex',200,200,3.75)
    R(80); e=emp((62,0,0)); cyl(1.25,.12,(0,0,0),mat(FOAM,.25),.05,(0,0,0),e); tor(1.12,.1,(0,0,.08),mat(TEAL),(0,0,0),e); cyl(.95,.06,(0,0,.07),mat('#FFFFFF',.3),.02,(0,0,0),e)
    sph((.36,.36,.3),(-.36,.25,.32),mat('#E9574A',.2),e); sph((.05,.05,.12),(-.36,.25,.66),mat('#4FA86A'),e); sph((.2,.08,.05),(-.22,.25,.66),mat('#5CC07C'),e,(0,-20,0))
    sph((.46,.34,.2),(.36,-.12,.22),mat('#FFFDF5',.35),e,(0,0,20)); sph((.19,.17,.15),(.36,-.12,.36),mat('#FFB92E',.15),e)
    for x,y in[(-.45,-.42),(-.18,-.5),(.02,.62),(.3,.55)]:
        cyl(.05,.18,(x,y,.18),mat('#8CCB7E',.5),.01,(0,0,0),e,20)
        for a in range(5): sph((.11,.11,.1),(x+.1*math.cos(a*1.257),y+.1*math.sin(a*1.257),.32),mat('#4FA86A',.6,0,.1),e)
    shoot('t_food',200,200,2.75)
    R(80); e=emp((76,0,-14)); box((1.65,2.15,.2),(0,0,0),mat(TEAL),.12,par=e); box((1.35,1.75,.08),(0,-.09,.12),mat('#FFFFFF',.4),.03,par=e); box((.8,.34,.2),(0,1.02,.15),ST(),.08,par=e)
    for i,y in enumerate((.45,-.05,-.55)):
        tube([(-.52,y,.2),(-.42,y-.11,.2),(-.24,y+.12,.2)],.05,mat(CORAL),e); box((.62,.1,.05),(.25,y,.18),mat(AQUA),.03,par=e)
    shoot('t_log',200,200,2.85); person()
def moon():
    R(100); Y=mat(GOLD,.3,.15,.5)
    pts=[]; n=60
    c=bpy.data.curves.new('m','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.12; c.bevel_depth=.16; c.bevel_resolution=8; sp=c.splines.new('POLY')
    for i in range(n+1): a=r2(50+260*i/n); pts.append((math.cos(a)*1.0,math.sin(a)*1.0))
    for i in range(1,n): a=r2(-50+ -0+ (0)); 
    import math as m
    # 안쪽 원호
    cx=.52; r=m.hypot(pts[-1][0]-cx,pts[-1][1]); a0=m.atan2(pts[-1][1],pts[-1][0]-cx); a1=m.atan2(pts[0][1],pts[0][0]-cx)
    a0=a0 if a0<0 else a0-2*m.pi; a1b=a1-2*m.pi if a1>0 else a1
    for i in range(1,n): a=a0+(a1b-a0)*i/n; pts.append((cx+r*m.cos(a),r*m.sin(a)))
    sp.points.add(len(pts)-1); sp.use_cyclic_u=True
    for q,p in zip(sp.points,pts): q.co=(*p,0,1)
    o=bpy.data.objects.new('m',c); o.rotation_euler=(r2(84),r2(18),r2(-16)); bpy.context.scene.collection.objects.link(o); c.materials.append(Y)
    for x,z,k in[(1.0,.75,.34),(.55,-.05,.2),(1.25,-.65,.24)]:
        for w in[(k,.07,k*.2),(k*.2,.07,k)]: sph(w,(x,-.4,z),mat('#FFF1B8',.25,.2))
    shoot('moon',300,300,3.4)
r2=math.radians
def sst(): stamp(False); stamp(True)
for n in A[1:]:
    t=time.time(); (hero(24) if n=='hero' else globals()[n]()); print('DONE',P,n,round(time.time()-t),flush=True)
