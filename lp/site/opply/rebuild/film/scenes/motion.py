# How the picture moves between two neighbouring frames, computed from the set and not guessed from the pictures; and what is hidden in one of the two.
# motion.py NAME [solve]   -> gz_NAME.npz (raw, per pair in out/mv_NAME) -> gf_NAME.npz: f[pairs,h,w,3] = shift x, shift y, whom to trust (-1 only the first frame shows this place, +1 only the second)
import sys,os,json,numpy as np; D='/home/claude/work/film/'
from gflowv import points,drops,SH
P_=json.load(open(D+'sel_p.json')); half=lambda a,b,H:sorted(list(range(a,b))+[f+.5 for f in H]); LS=[6]+list(range(21,53)); L2=[4,5,6,7,8,9,10,11,12,13]+list(range(20,38))
J=dict(h=('sh',list(range(13)),0,0),s=('sh',LS,0,0),f=('sh',list(range(60,86)),0,1),l=('ln',list(range(47)),0,0),l2=('ln',half(0,47,L2),0,0),p=('ai',list(range(100,116)),0,0),p2=('ai',half(100,116,range(103,113)),0,0),c=('ai',list(range(19)),0,0),v=('b',json.load(open(D+'sel_v.json')),0,0),
 p_h=('sh',list(range(13)),1,0),p_s=('sh',LS,1,0),p_f=('sh',P_['f'],1,1),p_l=('ln',P_['l'],1,0),p_p=('ai',list(range(100,116)),1,0),p_c=('ai',list(range(0,20,2)),1,0),p_v=('b',P_['v'],1,0))
def shoot(name):
    global bpy
    import cv2; from scipy.spatial import cKDTree; mod,frames,port,fin=J[name]; import up; from up import bpy,importlib,exr; from look import load; rx,ry=(480,262) if not port else (264,572); X,Y=(1920,1050) if not port else (720,1560); q0=.5 if mod=='b' else .25
    if mod=='b': import splash as SP; b0,sp0=SP.build,SP.spray; full=(lambda t_,m_,**k:(lambda o:(o.modifiers.clear(),o)[1])(b0(t_,m_,voxel=.02,res=.6)),sp0)
    t=dict(spp=1,rx=rx,ry=ry,gpu=False,q=q0,fin=bool(fin)); T='/tmp/mv_'+name+'.exr'
    if port: m,S=up.start(mod,t); fr=lambda f:up.frame(mod,m,S,f)
    else: m=importlib.import_module(mod); S=m.start(t); fr=lambda f:m.frame(S,f)
    s=S.sc; s.cycles.samples=1; s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=.01; s.cycles.max_bounces=0; s.cycles.sample_clamp_direct=0; s.cycles.sample_clamp_indirect=0; s.cycles.transparent_max_bounces=0; s.world=None
    mt=bpy.data.materials.new('dist'); mt.use_nodes=True; n=mt.node_tree; n.nodes.clear(); c=n.nodes.new('ShaderNodeCameraData'); e=n.nodes.new('ShaderNodeEmission'); cb=n.nodes.new('ShaderNodeCombineColor'); oi=n.nodes.new('ShaderNodeObjectInfo'); n.links.new(c.outputs['View Z Depth'],cb.inputs[0]); n.links.new(oi.outputs['Object Index'],cb.inputs[1]); n.links.new(cb.outputs[0],e.inputs[0]); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); bpy.context.view_layer.material_override=mt
    A=lambda M:np.array([list(r) for r in M]); MV={}
    if mod=='b':
        for q in S.HO: q.pass_index=1
        for q in S.jar['lid']+[S.under]: q.pass_index=2
        S.dust.pass_index=3; MV={1:S.root,2:S.lid,3:S.dust}
        for i,(q,_) in enumerate(S.fl): q.pass_index=10+i; MV[10+i]=q
    elif mod=='sh' and not fin:
        for q in sum(S.jar.values(),[]): q.pass_index=1
        MV={1:S.root}
    def rec(f,shot=False):
        if mod=='b': SP.build,SP.spray=full if shot else ((lambda *a,**k:m_link()),lambda *a,**k:None)
        d=fr(f) or {}; s.render.resolution_x,s.render.resolution_y=rx,ry; bpy.context.view_layer.update(); c=S.cam; q=c.data; r=dict(P=A(c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=X,y=Y)@c.matrix_world.inverted()),M={k:A(o.matrix_world) for k,o in MV.items()},k=(q.lens/100,q.lens/100/(q.dof.aperture_fstop*10),q.dof.focus_distance))
        if mod=='b': import b as B; r.update(t=min(d['t'],B.TF)+max(0,d['t']-B.TF)*.05,l=d['lift'],tip=np.array(S.tip))
        if shot:
            if mod=='b':
                for o,i in ((S.sp,5),(S.sy,6),(S.dr,7)):
                    if o: o.pass_index=i
            S.cam.data.dof.use_dof=False; exr(s); im=s.render.image_settings; im.exr_codec='ZIP'; im.color_depth='32'; im.color_mode='RGB'; up.render(T); a=load(T).astype(np.float64); r['z']=a[...,0]; r['id']=np.round(a[...,1]).astype(int)
        return r
    m_link=lambda:up.link(bpy.data.objects.new('x',None)); C={}; ZF={}
    def at(i):
        if i not in C: C[i]=rec(frames[i])
        return C[i]
    def zf(i):
        if i not in ZF:
            z=rec(frames[i],True)['z']; z=np.where(z<=1e-4,1e6,z); ZF[i]=cv2.dilate(z.astype(np.float32),np.ones((3,3),np.uint8)); [ZF.pop(k) for k in list(ZF) if k<i-1]
        return ZF[i]
    v,u=np.mgrid[0:ry,0:rx]; nx=(u+.5)/rx*2-1; ny=1-(v+.5)/ry*2; one=np.ones_like(nx); PT=D+'out/mv_'+name; os.makedirs(PT,exist_ok=True); FL=[];CO=[]
    for j,(a,b) in enumerate(zip(frames[:-1],frames[1:])):
        pf=f'{PT}/{j:04d}.npz'
        if os.path.exists(pf): q=np.load(pf); FL.append(q['F']); CO.append(q['C']); continue
        f=(a+b)/2 if b-a<9 else b; ca,cc=at(j),at(j+1); Za,Zb=zf(j),zf(j+1); m_=rec(f,True); z=m_['z']; ID=m_['id']; bg=z<=1e-4; z=np.where(bg,30,z); PM=m_['P']
        I=np.linalg.inv(PM); p0=np.einsum('ab,hwb->hwa',I,np.dstack([nx,ny,-one,one])); p1=np.einsum('ab,hwb->hwa',I,np.dstack([nx,ny,one,one])); p0=p0[...,:3]/p0[...,3:]; p1=p1[...,:3]/p1[...,3:]; w0=np.einsum('b,hwb->hw',PM[3,:3],p0)+PM[3,3]; w1=np.einsum('b,hwb->hw',PM[3,:3],p1)+PM[3,3]; W=p0+(p1-p0)*((z-w0)/(w1-w0))[...,None]; Wa,Wb=W.copy(),W.copy()
        for k in np.unique(ID[~bg]):
            g=(ID==k)&~bg; X_=W[g]
            if k in m_['M']:
                Mk=m_['M'][k]
                if abs(np.linalg.det(Mk))<1e-12: continue
                Mi=np.linalg.inv(Mk); q=X_@Mi[:3,:3].T+Mi[:3,3]
                for c_,out in ((ca,Wa),(cc,Wb)): Q=c_['M'][k]; out[g]=q@Q[:3,:3].T+Q[:3,3]
            elif k==7:
                for c_,out in ((ca,Wa),(cc,Wb)): out[g]=X_+(c_['tip']-m_['tip'])
            elif k in (5,6):
                tm=m_['t']
                if k==5: qg=np.linspace(0,1,46)**.85; bt=[max(tm-o.get('start',0),.021)*(1-qg) for o in SH]; rq=max(tm-.02,.021)*(1-np.linspace(0,1,60)); Pm,Pa,Pb=[points(SP,x,bt,rq) for x in (tm,ca['t'],cc['t'])]
                else: Pm,Pa,Pb=[drops(SP,x) for x in (tm,ca['t'],cc['t'])]
                _,ix=cKDTree(Pm).query(X_-np.array([0,0,m_['l']]))
                for Pq,c_,out in ((Pa,ca,Wa),(Pb,cc,Wb)): out[g]=X_+Pq[ix]-Pm[ix]+np.array([0,0,c_['l']-m_['l']])
        def pr(P,Wd): q=np.einsum('ab,hwb->hwa',P,np.dstack([Wd,one])); w=np.maximum(q[...,3],.05); return q[...,0]/w,q[...,1]/w,q[...,3]
        A_,B_=pr(ca['P'],Wa),pr(cc['P'],Wb); fl=np.dstack([(B_[0]-A_[0])*.5,-(B_[1]-A_[1])*.5]).clip(-.7,.7); F_,Ap,fo=m_['k']; coc=np.minimum(np.abs(Ap*F_*(z-fo)/(z*(fo-F_)))/.36*rx*.5,rx*.09)
        if bg.any() and not bg.all(): _,lb=cv2.distanceTransformWithLabels(bg.astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.nonzero(~bg); mp=np.zeros((lb.max()+1,2),int); mp[lb[ys,xs]]=np.stack([ys,xs],1); g=mp[lb]; fl=fl[g[...,0],g[...,1]]; coc=coc[g[...,0],g[...,1]]
        elif bg.all(): fl[:]=0
        # is this place seen in the first, in the second?
        def seen(Zq,sg,wp):
            qx=(nx+sg*fl[...,0])*.5+.5; qy=.5-(ny-sg*fl[...,1])*.5; px=qx*rx-.5; py=qy*ry-.5; ins=(px>-1)&(px<rx)&(py>-1)&(py<ry); zz=Zq[np.clip(np.round(py),0,ry-1).astype(int),np.clip(np.round(px),0,rx-1).astype(int)]; return np.where(bg,zz>1e5,wp<=zz*1.015+.02)&ins
        va,vb=seen(Za,-1,A_[2]),seen(Zb,1,B_[2]); V=vb.astype(float)-va.astype(float); FL.append(np.dstack([fl,V]).astype(np.float16)); CO.append(coc.astype(np.float16)); np.savez(pf,F=FL[-1],C=CO[-1])
        if j%10==0: print('>>',name,f,round(float(np.abs(fl).max()),3),'hidden in one',round(float((V!=0).mean()),3),flush=True)
    np.savez_compressed(D+'gz_'+name+'.npz',F=np.stack(FL),C=np.stack(CO),n=np.array(frames,float))
J['u']=('sun',list(range(53)),0,0); J['p_u']=('sun',P_['u'],1,0)
J['vh']=('b',sorted({x+d for x in json.load(open(D+'halves_v.json')) for d in (-.5,0,.5)}),0,0)
J['v3']=('b',json.load(open(D+'sel_v3.json')),0,0)
def veil(V,coc,F):
    """whom to trust, as soft as the edge of the thing that covers the place, and as wide as that thing travels between the two frames"""
    import cv2; el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); co=cv2.erode(coc.astype(np.float32),el(5)); fx,fy=F[...,0]*V.shape[1],F[...,1]*V.shape[0]; pos=np.zeros(V.shape,np.float32); neg=pos.copy()
    for sign,acc in ((1,pos),(-1,neg)):
        g=cv2.morphologyEx((V*sign>.5).astype(np.uint8),cv2.MORPH_CLOSE,el(1))
        if not g.any(): continue
        n,lab,st,_=cv2.connectedComponentsWithStats(g,connectivity=8); dt=cv2.distanceTransform(g,cv2.DIST_L2,5)
        for k in range(1,n):
            if st[k,4]<4: continue
            x,y,w,h=st[k,:4]; m=(lab[y:y+h,x:x+w]==k); th=2*float(dt[y:y+h,x:x+w][m].max()); c=float(np.median(co[y:y+h,x:x+w][m])); r=int(np.clip(max(1+.45*c,th*.95),1,26)); sg=float(np.clip(.7+.32*c,.7,8)); p=r+int(3*sg)+2
            x0,y0,x1,y1=max(0,x-p),max(0,y-p),min(V.shape[1],x+w+p),min(V.shape[0],y+h+p); q=(lab[y0:y1,x0:x1]==k).astype(np.uint8); q=cv2.dilate(q,el(r)); q=cv2.GaussianBlur(q.astype(np.float32),(0,0),sg); np.maximum(acc[y0:y1,x0:x1],np.clip(q*1.15,0,1),out=acc[y0:y1,x0:x1])
    return pos-neg
def veil2(V,coc,F):
    """same, but every place of the strip is widened by its own width: a thin line joined to a wide strip stays thin; where two strips meet the nearer one wins"""
    import cv2; el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); co=cv2.erode(coc.astype(np.float32),el(5)); A=[]; D_=[]
    for sign in (1,-1):
        g=cv2.morphologyEx((V*sign>.5).astype(np.uint8),cv2.MORPH_CLOSE,el(1)); acc=np.zeros(V.shape,np.float32); A.append(acc); D_.append(np.full(V.shape,1e3,np.float32))
        if g.sum()<4: continue
        n,lab,st,_=cv2.connectedComponentsWithStats(g,connectivity=8); u=np.zeros_like(g); sm=np.zeros(V.shape,np.float32); P=lambda a,p:cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_REPLICATE)
        for k in range(1,n):
            if st[k,4]<4: continue
            m=(lab==k).astype(np.uint8); c=float(np.median(co[m>0])); q=cv2.dilate(m,el(max(1,int(round(1+.45*c)))))
            for r in (1,2,3,4,6,8,10,13,16,20):
                o=cv2.morphologyEx(P(m,24),cv2.MORPH_OPEN,el(r))[24:-24,24:-24]
                if not o.any(): break
                q|=cv2.dilate(o,el(min(26,int(round(1.9*r+.45*c)))))
            b=np.clip(cv2.GaussianBlur(q.astype(np.float32),(0,0),float(np.clip(.7+.32*c,.7,8)),borderType=cv2.BORDER_REPLICATE)*1.15,0,1); np.maximum(acc,b,out=acc); u|=m
        D_[-1]=cv2.distanceTransform(1-u,cv2.DIST_L2,5)
    w=np.clip(.5+(D_[1]-D_[0])/5,0,1); both=(A[0]>0)&(A[1]>0); return np.where(both,A[0]*w-A[1]*(1-w),A[0]-A[1]).astype(np.float32)
def solve(name,fw=None):
    import cv2; q=np.load(D+'gz_'+name+'.npz'); port=J[name][2]; FL,CO=q['F'].astype(np.float32),q['C'].astype(np.float32); n,H,W,_=FL.shape; fw=fw or (240 if not port else 120); fh=round(fw*H/W); out=[]; S=[1.2,2.4,4.8,9.6,19.2]; r,c=np.mgrid[0:H,0:W]
    for i in range(n):
        f,coc=FL[i],CO[i]; lv=[f]
        for s in S: m=np.clip((coc-s*.25)/(s*.35),0,1); g=cv2.GaussianBlur(f*m[...,None],(0,0),s,borderType=cv2.BORDER_REPLICATE); w=cv2.GaussianBlur(m,(0,0),s,borderType=cv2.BORDER_REPLICATE); lv.append(np.where(w[...,None]>1e-3,g/np.maximum(w[...,None],1e-3),lv[-1]))
        t=np.clip(np.log2(np.maximum(coc,1e-3)*.8/S[0])+1,0,len(S)-1e-3); k=np.floor(t).astype(int); fr=(t-k)[...,None]; lv=np.stack(lv); a=lv[k,r,c]*(1-fr)+lv[np.minimum(k+1,len(S)),r,c]*fr
        a=np.dstack([cv2.medianBlur(a[...,j].astype(np.float32),3) for j in range(3)]); a[...,2]=(veil2 if os.environ.get('VEIL2') else veil)(FL[i][...,2],CO[i],FL[i]); out.append(cv2.resize(a,(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float16))
    o=np.stack(out); np.savez_compressed(D+'gf_'+name+'.npz',f=o,n=q['n']); print('>> solved',name,len(out),fw,fh,'max',round(float(np.abs(o[...,:2]).max()),4),flush=True)
if __name__=='__main__':
    A=sys.argv[1:]; sys.argv=['x']; os.environ['FJOB']='1'
    for name in [a for a in A if a in J]:
        if 'solve' not in A: shoot(name)
        solve(name)
        if len([a for a in A if a in J])>1 and 'solve' not in A: break
