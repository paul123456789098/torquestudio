# exact motion for the burst: every nut and cube by its own transform, the chocolate by the path of the drop it is made of.
# gflowv.py v | p_v [solve]   -> gz_NAME.npz (raw) -> gf_NAME.npz
import sys,os,json,numpy as np; D='/home/claude/work/film/'
def points(SP,t,q3,rq):
    """where the chocolate that left the jar at given moments is at clock t. q3: for every sheet the leaving times"""
    out=[]
    for k,o in enumerate(SH):
        o=dict(r0=.318,start=0,am=.3,wav=.05,bend=0,z0=.90,**{}) | o; tt=max(t-o['start'],.021); b=q3[k]; q=np.clip(1-b/tt,0,1); NA=560; NQ=len(q); th=np.linspace(0,2*np.pi,NA,endpoint=False); Per=SP.Per; seed=o['seed']; A=Per(seed,o['lob'],.6); B=Per(seed+1,o['lob'],.7); C=Per(seed+2,(2,3,5),.8); nf=o['nf']; F=Per(seed+3,(nf-5,nf-2,nf,nf+3,nf+7),0); F2=Per(seed+4,(5,7,9),.3)
        age=np.maximum(tt-np.minimum(b,tt),0); vZ=o['vz']*(1+o['am']*A(th)); vR=o['vr']*(1+.8*o['am']*B(th)); vT=o['vt']*(1+.3*C(th)); pul=np.clip(F(th)*.75+.25*F2(th),0,None); pul=(pul/pul.max())**1.5; kk=np.exp(-.5*(np.arange(-12,13)/3.6)**2); kk/=kk.sum(); sm=lambda x:np.convolve(np.r_[x[-12:],x,x[:12]],kk,'same')[12:-12]; pul=sm(pul); pul/=pul.max(); tip=np.clip((q-.72)/.28,0,1)**2; g1=1+.20*np.outer(pul,tip)*min(1,tt/.6)
        er=np.stack([np.sin(th),-np.cos(th)],1); et=np.stack([np.cos(th),np.sin(th)],1); a=age[None,:]; TH=np.outer(th,np.ones(NQ)); wav=o['wav']; bend=o['bend']; W=wav*np.sin(TH*5+a*6.5+seed+1.2*np.sin(TH*2+seed))*a*1.1+wav*.55*np.sin(TH*7-a*8+2*seed+.9*np.sin(TH*3+a*4))*a*a*.8+wav*.5*np.sin(TH*3+a*15)*a*a*.6
        R_=o['r0']+(vR[:,None]*g1)*(a*(1-bend)+bend*a**2.3/(tt**1.3+1e-6))+W; S_=vT[:,None]*a*(1+.25*a); Z_=o['z0']+(vZ[:,None]*g1)*a+.5*SP.G[2]*a*a+W*.35; X=er[:,None,0]*R_+et[:,None,0]*S_; Y=er[:,None,1]*R_+et[:,None,1]*S_; out.append(np.stack([X,Y,Z_],-1)[::3].reshape(-1,3))
    tt=max(t-.02,.021); q=np.clip(1-rq/tt,0,1); age=tt*q; vv=2.15*(.62+.38*q**.8); x=.10*age**1.6+.05*np.sin(age*6+5)*age; y=.04*age**1.6+.05*np.cos(age*5+10)*age; z=.82+vv*age+.5*SP.G[2]*age**2; out.append(np.stack([x,y,z],1)); return np.concatenate(out)
SH=[dict(seed=11,vz=2.02,vr=.46,vt=.55,nf=21,am=.20,bend=.40,wav=.055,lob=(2,3,5)),dict(seed=37,vz=1.34,vr=.98,vt=-.46,nf=29,am=.24,start=.05,r0=.322,bend=.62,wav=.080,lob=(2,3,4)),dict(seed=53,vz=.74,vr=.84,vt=.40,nf=35,am=.34,start=.12,r0=.326,bend=.45,wav=.07,lob=(1,3,4))]
def drops(SP,t,seed=21,n=420):
    RG=np.random.default_rng(seed); th=RG.uniform(0,6.283,n); lob=.5+.5*np.sin(th*3+1.1)*np.sin(th*2+.4); el=np.clip(RG.normal(1.02,.30,n),.25,1.5); sp=RG.uniform(1.55,2.75,n)*(.72+.45*lob); born=RG.uniform(.02,.42,n); RG.random(n); r0=RG.uniform(.20,.36,n); er=np.stack([np.sin(th),-np.cos(th),0*th],1); d=er*np.cos(el)[:,None]+np.array([0,0,1.])*np.sin(el)[:,None]; q=np.maximum(t-born,0)[:,None]; dr=(1-np.exp(-q*.55))/.55; return er*r0[:,None]+np.array([0,0,.93])+d*sp[:,None]*dr+.5*SP.G*q*q
def shoot(name):
    from scipy.spatial import cKDTree
    port=name.startswith('p_'); import up; from up import bpy,exr; from look import load; import b as B, splash as SP
    rx,ry=(480,262) if not port else (264,572); frames=json.load(open(D+('sel_p.json' if port else 'sel_v.json'))); frames=frames['v'] if port else frames; t=dict(spp=1,rx=rx,ry=ry,gpu=False,q=.5); T='/tmp/gf_'+name+'.exr'
    if port: m,S=up.start('b',t); fr=lambda f:up.frame('b',m,S,f)
    else: S=B.start(t); fr=lambda f:B.frame(S,f)
    s=S.sc; s.cycles.samples=1; s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=.01; s.cycles.max_bounces=0; s.cycles.sample_clamp_direct=0; s.cycles.sample_clamp_indirect=0; s.world=None; s.cycles.transparent_max_bounces=0
    mt=bpy.data.materials.new('dist'); mt.use_nodes=True; n=mt.node_tree; n.nodes.clear(); c=n.nodes.new('ShaderNodeCameraData'); e=n.nodes.new('ShaderNodeEmission'); cb=n.nodes.new('ShaderNodeCombineColor'); oi=n.nodes.new('ShaderNodeObjectInfo'); n.links.new(c.outputs['View Z Depth'],cb.inputs[0]); n.links.new(oi.outputs['Object Index'],cb.inputs[1]); n.links.new(cb.outputs[0],e.inputs[0]); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); bpy.context.view_layer.material_override=mt
    for q in S.HO: q.pass_index=1
    for q in S.jar['lid']+[S.under]: q.pass_index=2
    S.dust.pass_index=3
    for i,(q,_) in enumerate(S.fl): q.pass_index=10+i
    X,Y=(1920,1050) if not port else (720,1560); build0,spray=SP.build,SP.spray; build=lambda t_,m_,**k:(lambda o:(o.modifiers.clear(),o)[1])(build0(t_,m_,voxel=.02,res=.6)); bpy.context.view_layer.update()
    A=lambda M:np.array([list(r) for r in M])
    def rec(f,light=True):
        if light: SP.build=lambda *a,**k:B.link(bpy.data.objects.new('x',None)); SP.spray=lambda *a,**k:None
        else: SP.build,SP.spray=build,spray
        d=fr(f); s.render.resolution_x,s.render.resolution_y=rx,ry; bpy.context.view_layer.update(); c=S.cam; q=c.data; P=A(c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=X,y=Y)@c.matrix_world.inverted()); M={1:A(S.root.matrix_world),2:A(S.lid.matrix_world),3:A(S.dust.matrix_world)}; M.update({10+i:A(o.matrix_world) for i,(o,_) in enumerate(S.fl)}); tm=min(d['t'],B.TF)+max(0,d['t']-B.TF)*.05; return dict(P=P,M=M,t=tm,l=d['lift'],tip=np.array(S.tip),k=(q.lens/100,q.lens/100/(q.dof.aperture_fstop*10),q.dof.focus_distance))
    C=[rec(f) for f in frames]; print('>> cameras',len(C),flush=True); v,u=np.mgrid[0:ry,0:rx]; nx=(u+.5)/rx*2-1; ny=1-(v+.5)/ry*2; one=np.ones_like(nx); FL=[];CO=[];BG=[]
    PT=D+'out/gfv_'+name; os.makedirs(PT,exist_ok=True)
    for j,(a,b) in enumerate(zip(frames[:-1],frames[1:])):
        pf=f'{PT}/{j:04d}.npz'
        if os.path.exists(pf): q_=np.load(pf); FL.append(q_['F']); CO.append(q_['C']); BG.append(q_['B']); continue
        f=(a+b)/2; m=rec(f,False)
        if S.sp: S.sp.pass_index=5
        if S.sy: S.sy.pass_index=6
        if S.dr: S.dr.pass_index=7
        S.cam.data.dof.use_dof=False; exr(s); s.render.image_settings.exr_codec='ZIP'; s.render.image_settings.color_depth='32'; s.render.image_settings.color_mode='RGB'; up.render(T) if hasattr(up,'render') else None; r=load(T).astype(np.float64); z=r[...,0]; ID=np.round(r[...,1]).astype(int); bg=z<=1e-4; z=np.where(bg,30,z)
        I=np.linalg.inv(m['P']); p0=np.einsum('ab,hwb->hwa',I,np.dstack([nx,ny,-one,one])); p1=np.einsum('ab,hwb->hwa',I,np.dstack([nx,ny,one,one])); p0=p0[...,:3]/p0[...,3:]; p1=p1[...,:3]/p1[...,3:]; w0=np.einsum('b,hwb->hw',m['P'][3,:3],p0)+m['P'][3,3]; w1=np.einsum('b,hwb->hw',m['P'][3,:3],p1)+m['P'][3,3]; W=p0+(p1-p0)*((z-w0)/(w1-w0))[...,None]
        ca,cb_=C[j],C[j+1]; Wa,Wb=W.copy(),W.copy()
        for k in np.unique(ID[~bg]):
            g=(ID==k)&~bg; X_=W[g]
            if k in m['M'] and k!=0:
                Mi=np.linalg.inv(m['M'][k]) if abs(np.linalg.det(m['M'][k]))>1e-12 else None
                if Mi is None: continue
                q=X_@Mi[:3,:3].T+Mi[:3,3]
                for c_,out in ((ca,Wa),(cb_,Wb)): Q=c_['M'][k]; out[g]=q@Q[:3,:3].T+Q[:3,3]
            elif k==7:
                for c_,out in ((ca,Wa),(cb_,Wb)): out[g]=X_+(c_['tip']-m['tip'])
            elif k in (5,6):
                if k==5: qg=np.linspace(0,1,46)**.85; bt=[max(m['t']-o.get('start',0),.021)*(1-qg) for o in SH]; rq=max(m['t']-.02,.021)*(1-np.linspace(0,1,60)); Pm,Pa,Pb=[points(SP,x,bt,rq) for x in (m['t'],ca['t'],cb_['t'])]
                else: Pm,Pa,Pb=[drops(SP,x) for x in (m['t'],ca['t'],cb_['t'])]
                L0=np.array([0,0,m['l']]); _,ix=cKDTree(Pm).query(X_-L0); 
                for P_,c_,out in ((Pa,ca,Wa),(Pb,cb_,Wb)): out[g]=X_+P_[ix]-Pm[ix]+np.array([0,0,c_['l']-m['l']])
        def pr(P,Wd): q=np.einsum('ab,hwb->hwa',P,np.dstack([Wd,one])); w=np.maximum(q[...,3],.05); return q[...,0]/w,q[...,1]/w
        A_,B_=pr(ca['P'],Wa),pr(cb_['P'],Wb); fl=np.dstack([(B_[0]-A_[0])*.5,-(B_[1]-A_[1])*.5]).clip(-.7,.7); F_,Ap,fo=m['k']; coc=np.abs(Ap*F_*(z-fo)/(z*(fo-F_)))/.36*rx*.5; FL.append(fl.astype(np.float16)); CO.append(np.minimum(coc,rx*.09).astype(np.float16)); BG.append(bg); np.savez(pf,F=FL[-1],C=CO[-1],B=bg)
        if j%10==0: print('>>',name,f,round(float(np.abs(fl[~bg]).max()) if (~bg).any() else 0,3),flush=True)
    np.savez_compressed(D+'gz_'+name+'.npz',F=np.stack(FL),C=np.stack(CO),B=np.stack(BG),n=np.array(frames,float))
def solve(name,fw=None):
    import cv2; q=np.load(D+'gz_'+name+'.npz'); port=name.startswith('p_'); FL,CO,BG=q['F'].astype(np.float32),q['C'].astype(np.float32),q['B']; n,H,W,_=FL.shape; fw=fw or (240 if not port else 120); fh=round(fw*H/W); out=[]; S=[1.2,2.4,4.8,9.6,19.2]; r,c=np.mgrid[0:H,0:W]
    for i in range(n):
        f,coc,bg=FL[i].copy(),CO[i].copy(),BG[i]
        if (~bg).any() and bg.any(): _,lb=cv2.distanceTransformWithLabels(bg.astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.nonzero(~bg); mp=np.zeros((lb.max()+1,2),int); mp[lb[ys,xs]]=np.stack([ys,xs],1); g=mp[lb]; f=f[g[...,0],g[...,1]]; coc=coc[g[...,0],g[...,1]]
        elif bg.all(): f[:]=0
        lv=[f]
        for s in S: m=np.clip((coc-s*.25)/(s*.35),0,1); g=cv2.GaussianBlur(f*m[...,None],(0,0),s,borderType=cv2.BORDER_REPLICATE); w=cv2.GaussianBlur(m,(0,0),s,borderType=cv2.BORDER_REPLICATE); lv.append(np.where(w[...,None]>1e-3,g/np.maximum(w[...,None],1e-3),lv[-1]))
        t=np.clip(np.log2(np.maximum(coc,1e-3)*.8/S[0])+1,0,len(S)-1e-3); k=np.floor(t).astype(int); fr=(t-k)[...,None]; lv=np.stack(lv); a=lv[k,r,c]*(1-fr)+lv[np.minimum(k+1,len(S)),r,c]*fr; a=np.dstack([cv2.medianBlur(a[...,j].astype(np.float32),3) for j in (0,1)]); out.append(cv2.resize(a,(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float16))
    np.savez_compressed(D+'gf_'+name+'.npz',f=np.stack(out),n=q['n']); print('>> solved',name,len(out),fw,fh,'max',round(float(np.abs(np.stack(out)).max()),4),flush=True)
if __name__=='__main__':
    A=sys.argv[1:]; sys.argv=['x']; os.environ['FJOB']='1'; name=A[0]
    if 'solve' not in A: shoot(name)
    solve(name,int(A[2]) if len(A)>2 else None)
