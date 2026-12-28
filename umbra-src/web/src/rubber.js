import {T,S} from './engine.js'; import {View} from './view.js'; import {Shoe,soleB,ss,sat,mix,damp} from './shoe.js'; 
/** seen from under a glass plate lit from its edges: wherever rubber touches the glass, light gets out */
export class Rubber extends View{
  constructor(E,el,app){ super(E,el,app); this.shoe=new Shoe(E,app.sg,{low:['lace','tongue','tab','insole','cagel','cagem','plate'],mid:false}); for(const k of ['shell','upper','trim']) if(app.sg[k].mid) this.shoe.parts[k].geometry=app.sg[k].mid; this.scene.add(this.shoe.g);
    this.env=E.env({top:[.10,.11,.14],mid:[.004,.005,.008],low:[.0015,.0018,.003],panels:[{p:[0,-7,6],w:14,h:3,c:[1.6,2.0,2.9],soft:.5},{p:[-9,0,2.2],w:3,h:6,c:[1.4,1.9,3.0],soft:.5},{p:[10,3,2.4],w:3,h:6,c:[2.4,1.2,.6],soft:.5}]});
    this.hot=E.env({top:[.10,.10,.12],mid:[.06,.013,.004],low:[.50,.092,.0155],glow:[[0,0,-1,3,.35,.062,.010]],panels:[{p:[0,-7,6],w:14,h:3,c:[1.6,2.0,2.9],soft:.5},{p:[10,3,2.4],w:3,h:6,c:[3,1.2,.5],soft:.5}]});
    this.sm=E.shadowTarget(1024); this.load=0; this.cop=40; this.px=null; this.push=0; this.step=new T.Vector4(0,150,74,0);
    this.comp(FRAG,{tPr:{value:E.tex.print},tGl:{value:E.tex.glow},tTx:{value:E.tex.words},uCop:{value:new T.Vector4()},uTr:{value:new T.Vector4()},uBand:{value:44},uTs:{value:new T.Vector4()}}); }
  fit(w,h){ const c=this.cam; c.fov=22; c.up.set(0,-1,0); this.k=Math.min(w/440,3.75); const H=h/this.k/100; const D=H/2/Math.tan(c.fov*Math.PI/360); this.D=D; const a=.17, cy=(h*.5-this.midY(h))/this.k/100; c.position.set(0,-Math.sin(a)*D-cy*0,-Math.cos(a)*D); c.lookAt(0,0,0); c.updateMatrixWorld(); this.shiftPx=cy*this.k*100; }
  midY(h){ return 44+(h-44)*.47; }
  frame(W,H){ return [W,H,0,-(this.shiftPx||0)*this.E.d]; }
  update(dt,app){ const H=app.h,h=this.h; // from the moment the plate edge shows to the moment the text leaves
    const y=this.rect.top/H, a=.62, b=-(h/H-1)-.10; const q=app.dbg.rp??sat((a-y)/(a-b)); this.q=q;
    const down=ss(0,.13,q), off=ss(.70,.92,q), roll=sat((q-.10)/.62); const hold=this.dn?1:0; this.push=damp(this.push,hold,10,dt);
    const land=.20,toe=-.50; const e=ss(0,1,roll)*.35+roll*.65; let pitch=e<.30?mix(land,0,ss(0,.30,e)):toe*Math.pow(sat((e-.52)/.48),1.6); let load=Math.pow(Math.sin(Math.PI*sat((q-.09)/.66)),.8); load=Math.min(1,load*(1-off)+.35*this.push+app.pulse*.10*(1-off)); let z=.0+(1-down)*70+off*off*170; if(off>0) pitch-=off*.18;
    const cs=Math.cos(pitch),sn=Math.sin(pitch),A=pitch<0?225:62; this.shoe.stand((A-152)*(1-cs)+(soleB(A)-20)*sn,z,pitch); this.cop=mix(42,262,ss(.02,.98,e)); this.load=load; this.off=off; this.step.set(11*load,this.cop,80,0); this.flat=load;
    const l=app.dbg.rp!==undefined?load:damp(this.l??load,load,12,dt); const mv=Math.abs((this.l??0)-l)>1e-4; this.l=l; return mv||Math.abs(this.push-hold)>.003; }
  press(e){ const r=this.rect,y=e.clientY-r.top; if(y<44||this.q<.1||this.q>.8) return false; if(Math.abs(y-this.midY(this.h))>230) return false; this.dn=true; return e.pointerType==='mouse'; }
  release(){ this.dn=false; }
  light(){ const l=this.l; S.uStep.value.copy(this.step); S.uSole.value.x=this.flat; S.uEnv.value=this.env; S.uEnvB.value=this.hot; S.uEnvMix.value=l*.55*(1-this.off); S.uEnvI.value=1; S.uKeyDir.value.set(-.25,-.55,.80).normalize(); S.uKeyCol.value.set(2.2,2.5,3.1); S.uKeySize.value=.14; S.uRimDir.value.set(.5,.7,.35).normalize(); S.uRimCol.value.set(2.6,1.0,.4).multiplyScalar(1-this.off*.8); const u=this.mat.uniforms; u.uCop.value.set(this.cop,l*(1-this.off),62,this.off); u.uTr.value.set(this.cop,sat((this.q-.10)/.08),0,0); u.uTs.value.set(this.k,this.w,this.h,this.midY(this.h)); S.uEnvI.value=mix(1,.18,this.off); S.uKeyCol.value.multiplyScalar(1-this.off*.9); }
  shadows(){ this.E.shadow(this.scene,this.sm,S.uKeyDir.value,new T.Vector3(0,0,.7),2.6,.08,'S'); }
}
const FRAG=`uniform sampler2D tPr,tTx,tGl; uniform vec4 uCop,uTr,uTs; uniform float uBand;
vec3 ember(float i){ return vec3(1.,.150,.018)*i*1.55+vec3(.75,.33,.085)*i*i*.62; }
void main(){ float yp=(1.-u.y)*uTs.z;
 if(yp<uBand){ // the front edge of the plate, light runs inside it
  float v=yp/uBand,x=u.x*uTs.y; float ch=exp(-sq((v-.040)/.028))+.7*exp(-sq((v-.962)/.024)); float lamp=0.; for(int i=-1;i<=1;i++){ float c=(floor(x/126.)+.5+float(i))*126.; lamp+=exp(-sq((x-c)/46.)); } float core=exp(-sq((v-.52)/.36)); vec3 r=envS(normalize(vec3((u.x-.5)*1.4,-.9,.25+(.5-v)*.35)),.12);
  vec3 c=vec3(.0030,.0052,.0054)+vec3(.62,.088,.0105)*core*(.60+.40*lamp)*(.16+.60*uCop.y)+vec3(.05,.010,.003)*(1.-v)+r*.04; float f=smoothstep(0.,.10,v)*smoothstep(1.,.90,v); c=mix(c*.35+vec3(1.0,.27,.07)*ch*(.30+.60*uCop.y)+r*.30*ch,c,f); o=vec4(c,1.); return; }
 vec3 d=ray(u); float t=-cameraPosition.z/d.z; vec2 m=(cameraPosition+d*t).xy*100.; vec4 a=obj(u);
 float g=exp(-sq(length((d.xy-vec2(-.10,.02))/vec2(.46,.30)))); vec3 bg=vec3(.0014,.0018,.0028)+vec3(.0045,.0060,.0095)*g;
 vec3 c=a.rgb+bg*(1.-a.a); float sx=m.x+152.; vec2 q=vec2(sx/310.,(m.y+67.8)/135.6), w2=vec2((sx+155.)/620.,(m.y+135.6)/271.2);
 float now=exp(-sq((sx-uCop.x)/uCop.z)), tr=smoothstep(uCop.x+58.,uCop.x-30.,sx)*uTr.y; float E1=max(tr*.50,now*uCop.y*1.1), E0=E1*mix(1.,1.25,uCop.w);
 float inb=step(0.,q.x)*step(q.x,1.)*step(0.,q.y)*step(q.y,1.); vec2 qc=clamp(q,0.,1.); vec4 pt=texture(tPr,qc); float l=pt.r*inb; vec3 gl=texture(tGl,clamp(w2,0.,1.)).rgb; gl=max(gl-.03,0.); gl*=gl; float pr=.70+.45*pt.g; c=mix(c,c*.30,l*min(E0*1.4,1.)); c+=ember(l*E0*pr); c+=vec3(1.,.135,.014)*(gl.r*.12+gl.g*.085+gl.b*.045)*E0;
 // the words are printed by the same rubber
 float mx=max(28.,uTs.y*.037)/uTs.x, tw=uTs.y/uTs.x-2.*mx, sX=(m.x+tw*.5)/tw, sc=tw/3072., vy=m.y;
 float topc=-(uTs.w-uBand-58.)/uTs.x, th=384.*sc, bot=118.; vec3 k=vec3(0.); if(vy>topc&&vy<topc+th) k=texture(tTx,vec2(sX,1.-(vy-topc)/th*.5)).rgb; else if(vy>bot&&vy<bot+th) k=texture(tTx,vec2(sX,.5-(vy-bot)/th*.5)).rgb; if(sX<0.||sX>1.) k=vec3(0.);
 float wn=exp(-sq((m.x-(uCop.x-152.))/120.))*uCop.y, wt=smoothstep(uCop.x-152.+90.,uCop.x-152.-40.,m.x)*uTr.y; float wE=max(wt*.55,wn*1.1)*mix(1.,1.2,uCop.w); float fr=.55+.6*texture(tFoam,m/9.3).z; c=mix(c,vec3(.115,.108,.100)*fr,k.r*(1.-sat(wE*2.))); c=mix(c,c*.3,k.r*sat(wE*1.4)); c+=ember(k.r*wE*.95)+vec3(1.,.135,.014)*k.b*k.b*.075*wE;
 o=vec4(c*uExp,1.); }`;
