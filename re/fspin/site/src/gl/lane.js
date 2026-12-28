import * as THREE from 'three'; import {material,SOLV,SOLF} from './mat.js';
const V3=(...a)=>new THREE.Vector3(...a),V4=(...a)=>new THREE.Vector4(...a);
/* a steel board on short legs that carries the form; it always faces the camera, so the fields lie flat on it */
const FACE=SOLF.replace('uniform vec4 uM;','uniform vec4 uM; uniform vec2 uHalf; uniform mat3 uRot;').replace('vec3 f0=mix(',`vec3 col=uCol;float mt=uM.y;
 if(vOn.z>.5){vec2 e=uHalf-abs(vO.xy);float fr=min(e.x,e.y);vec2 b=e-vec2(.034);float d=length(b),bolt=ss(.0105,.0098,d);
  if(fr>.013){col=vec3(.074,.075,.079);mt=0.;r=.50+(m.x-.5)*.22;}
  float gr=ss(.0145,.0130,fr)*ss(.0110,.0130,fr);if(gr>0.){col*=1.-.85*gr;}
  if(bolt>0.){vec2 g=b/max(d,1e-4);float hx=ss(.0048,.0042,max(abs(b.x)*.866+abs(b.y)*.5,abs(b.y)));N=normalize(N-uRot*vec3(g*sign(vO.xy)*ss(.006,.0098,d)*.9,0.));col=mix(vec3(.50,.49,.47),vec3(.02),hx);mt=1.;r=mix(.28,.6,hx);}
  else{col*=1.-.55*ss(.0165,.0105,d)*step(.013,fr);}
  nv=max(dot(N,V),.02);I=basis(N,V);l=ltc(I,nv,r);}
 vec3 f0=mix(`).replace('mix(vec3(.04),uCol,uM.y)','mix(vec3(.034),col,mt)').replace('if(uM.y<.5)E+=','if(mt<.5)E+=').replace('E*uCol*(1.-uM.y)','E*col*(1.-mt)');
const BLK='in vec3 position;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;void main(){vec4 w=modelMatrix*vec4(position,1.);w.z=-w.z;gl_Position=projectionMatrix*viewMatrix*w;}';
export function lane(A,S){
  const g=new THREE.Group(),mg=new THREE.Group(),met={value:A.T.met},ev={value:new THREE.Matrix3()},half={value:new THREE.Vector2(.3,.3)},rot={value:new THREE.Matrix3()},U1=(c,m)=>({uCol:{value:V3(...c)},uM:{value:V4(...m)},tMet:met,uEnv:ev,uHalf:half,uRot:rot});
  const body=new THREE.Mesh(new THREE.BufferGeometry(),material(SOLV,FACE,U1([.17,.17,.175],[.34,1,0,0]))),blk=material(SOLV,SOLF,U1([.10,.10,.105],[.36,1,0,0])),mir=new THREE.Mesh(new THREE.PlaneGeometry(1,1),material(BLK,'void main(){o=vec4(.010,.010,.011,1.);}',{},{HDR:1},{side:THREE.DoubleSide}));
  const legs=[0,1,2,3].map(()=>new THREE.Mesh(new THREE.CylinderGeometry(.0115,.0115,1,24,1),blk)),feet=[0,1,2,3].map(()=>new THREE.Mesh(new THREE.CylinderGeometry(.026,.030,.010,32,1).rotateX(Math.PI/2),blk));
  g.add(body,...legs);const fw=new THREE.Group();fw.add(...feet);for(const o of[body,mir,...legs,...feet])o.frustumCulled=false;mg.add(mir);S.fg.add(g,fw);S.mr.add(mg);
  const api={g,m:mg,fw,half,
    // rect of the board in css px, camera, picture area; ground line in px where the feet stand
    place(cam,q,b,ground){const un=(x,y)=>V3((x-q.x)/q.w*2-1,1-(y-q.y)/q.h*2,.5).unproject(cam).sub(cam.position),f=V3(0,0,-1).applyQuaternion(cam.quaternion),at=(x,y,Z)=>{const d=un(x,y);return cam.position.clone().addScaledVector(d,Z/d.dot(f))},ray=un(b.x+b.w/2,ground),Z=ray.multiplyScalar(-cam.position.z/ray.z).dot(f);
      const a=at(b.x,b.y,Z),c=at(b.x+b.w,b.y,Z),d=at(b.x,b.y+b.h,Z),w=a.distanceTo(c),h=a.distanceTo(d),mid=c.clone().add(d).multiplyScalar(.5),up=a.clone().sub(d).normalize(),rt=c.clone().sub(a).normalize();
      if(Math.abs(half.value.x*2-w)>1e-4||Math.abs(half.value.y*2-h)>1e-4){half.value.set(w/2,h/2);const s=new THREE.Shape(),r=.012,X=w/2-.0022,Y=h/2-.0022;s.moveTo(-X+r,-Y);s.lineTo(X-r,-Y);s.absarc(X-r,-Y+r,r,-Math.PI/2,0);s.lineTo(X,Y-r);s.absarc(X-r,Y-r,r,0,Math.PI/2);s.lineTo(-X+r,Y);s.absarc(-X+r,Y-r,r,Math.PI/2,Math.PI);s.lineTo(-X,-Y+r);s.absarc(-X+r,-Y+r,r,Math.PI,Math.PI*1.5);body.geometry.dispose();body.geometry=new THREE.ExtrudeGeometry(s,{depth:.020,bevelEnabled:true,bevelThickness:.0022,bevelSize:.0022,bevelSegments:3,curveSegments:10}).translate(0,0,-.0222)}
      g.position.copy(mid);g.quaternion.copy(cam.quaternion);rot.value.setFromMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(cam.quaternion));mir.position.copy(mid);mir.quaternion.copy(cam.quaternion);mir.scale.set(w,h,1);
      // front legs go on in the plane of the board, rear ones lean the other way
      const F=[];[-1,1].forEach((sd,i)=>{const x=sd*(w/2-.075),p=mid.clone().addScaledVector(rt,x).addScaledVector(up,-h/2),l=p.z/up.z,fz=p.clone().addScaledVector(up,-l);F.push(fz);const L=legs[i],top=.10;L.position.set(x,-h/2-l/2+top/2,-.016);L.scale.set(1,l+top,1);feet[i].position.set(fz.x,fz.y,.005);
        const k=legs[i+2],o=mid.clone().addScaledVector(rt,x*.96).addScaledVector(up,h*.1).addScaledVector(f,.03),back=V3(f.x,f.y,0).normalize(),e=V3(o.x,o.y,0).addScaledVector(back,.26),A1=o.clone().sub(mid).applyQuaternion(g.quaternion.clone().invert()),B1=e.clone().sub(mid).applyQuaternion(g.quaternion.clone().invert()),v=B1.clone().sub(A1);k.position.copy(A1).add(B1).multiplyScalar(.5);k.scale.set(.8,v.length(),.8);k.quaternion.setFromUnitVectors(V3(0,1,0),v.normalize());feet[i+2].position.set(e.x,e.y,.005)});
      return F},
    show(v){g.visible=mg.visible=fw.visible=v},
    box(){const p=g.position,w=half.value.x+.05,h=half.value.y+.12;return[p.x-w,p.y-.3,0,p.x+w,p.y+.45,p.z+h]}};
  api.show(false);return api}
