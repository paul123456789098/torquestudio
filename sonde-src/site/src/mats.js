// which surface every named material of the models becomes
import * as THREE from 'three'; import { G,hw } from './hw.js'; import { uHr,uTg } from './policy.js'; import { uLcd,uLcdOn } from './console.js';
const val=v=>({value:v});
const paint={det:'dP',ds:.06,dt:.042,dr:.12},metal={det:'dM',ds:.035,dt:.03,dr:.08};
const GR=`
#ifdef GRILLE
if(vU.x>.0001&&abs(vO.x)<165.5&&abs(vO.z-22.2)<18.2){float bi=floor((vP.z-uLedZ)/44.45);vec2 h=vec2(vU.x,1.-vU.y);vec4 t=texture2D(uLed,vec2(h.x,(bi*8.+h.y*8.)/64.));float wall=vV.y;float dep=vV.x;
 vec3 lc=mix(uLedA,uLedB,t.g)*t.r;em+=lc*wall*(.10+.52*dep*dep)*.62;em+=lc*(1.-wall)*.012;col*=mix(1.,.62,wall*dep);occ*=mix(1.,.25,wall*dep);gGr=wall*dep;}
#endif`;
const DIFF=`
{float bi=floor((vP.z-uLedZ)/44.45);vec2 l=vec2(vO.x,vO.z-22.225);float dz=4.3301;float r=clamp(floor((l.y+15.155)/dz+.5),0.,7.);float sh=mod(r,2.)>.5?1.25:-1.25;float c=clamp(floor((l.x+162.5-sh)/5.+.5),0.,65.);vec4 t=texture2D(uLed,vec2((c+.5)/66.,(bi*8.+r+.5)/64.));vec2 o=l-vec2(-162.5+c*5.+sh,-15.155+r*dz);em+=mix(uLedA,uLedB,t.g)*t.r*(1.35-.16*dot(o,o)*.5);}`;
const B={
 shell:{col:[.56,.55,.52],rou:.50,...paint},blade:{col:[.50,.505,.50],rou:.44,...paint,defs:{GRILLE:1},surf:GR,extra:'float gGr=0.;'},dark:{col:[.018,.02,.022],rou:.6},graphite:{col:[.035,.038,.042],rou:.42,...paint},
 'blade:night':{col:[.016,.030,.075],rou:.40,coat:.35,...paint},'blade:cream':{col:[.74,.705,.61],rou:.46,...paint},'blade:graph':{col:[.040,.043,.047],rou:.44,...paint},'blade:orange':{col:[.82,.105,.012],rou:.42,coat:.8,det:'dP',ds:.05,dt:.018},'blade:led':{col:[.040,.043,.047],rou:.44,...paint,defs:{GRILLE:1},surf:GR,extra:'float gGr=0.;'},
 post:{col:[.022,.024,.027],rou:.46,...paint},steel:{col:[.60,.60,.585],met:1,rou:.34,...metal},alu:{col:[.78,.78,.77],met:1,rou:.30,...metal},orange:{col:[.86,.088,.010],rou:.34,coat:.5,det:'dP',ds:.03,dt:.02},rubber:{col:[.014,.014,.014],rou:.75},port:{col:[.045,.047,.05],rou:.38},ceramic:{col:[.70,.66,.56],rou:.35},white:{col:[.78,.77,.73],rou:.4},
 flip:{col:[.03,.031,.033],rou:.42,surf:'{bool bk=vO.y>0.;float ed=smoothstep(3.5,4.1,length(vO.xz));col=bk?uFl:vec3(.016,.017,.018);ro=bk?.62:.45;col*=1.-.35*ed;}',extra:'uniform vec3 uFl;',un:{uFl:{value:new THREE.Color(.80,.765,.66)}}},
 diff:{col:[.015,.016,.017],rou:.8,surf:DIFF},led:{col:[.62,.63,.62],rou:.3},glass:{col:[.02,.02,.02],rou:.05},
 plaster:{col:[.72,.665,.57],rou:.88,det:'dS',ds:.28,dt:.0045},oak:{col:[.40,.235,.115],rou:.46,det:'dO',ds:.3,dt:.0095,wood:1},oakfloor:{col:[.30,.172,.083],rou:.44,det:'dO',ds:.35,dt:.0075,wood:1},sheet:{col:[.76,.73,.67],rou:.92,det:'dL',ds:.35,dt:.16},duvet:{col:[.79,.755,.69],rou:.94,det:'dL',ds:.42,dt:.13,side:2},pillow:{col:[.81,.78,.72],rou:.94,det:'dL',ds:.35,dt:.16},
 sock:{col:[.30,.31,.32],rou:.96,det:'dW',ds:.5,dt:.19},sockaccent:{col:[.78,.13,.025],rou:.96,det:'dW',ds:.5,dt:.19},brass:{col:[.78,.54,.24],met:1,rou:.24},opal:{col:[.9,.86,.78],rou:.35},book1:{col:[.09,.15,.21],rou:.72},book2:{col:[.58,.12,.045],rou:.7},book3:{col:[.70,.64,.50],rou:.7},page:{col:[.80,.76,.66],rou:.9},phone:{col:[.02,.022,.025],rou:.2},phoneback:{col:[.28,.30,.32],rou:.35},
 rug:{col:[.45,.42,.365],rou:.98,det:'dW',ds:.6,dt:.06},slipper:{col:[.19,.20,.21],rou:.96,det:'dW',ds:.5,dt:.12},mug:{col:[.79,.77,.72],rou:.22},coffee:{col:[.05,.022,.01],rou:.12},leaf:{col:[.09,.17,.07],rou:.5,side:2},pot:{col:[.54,.27,.16],rou:.8},laptop:{col:[.60,.61,.61],met:1,rou:.36,...metal},blackp:{col:[.03,.03,.03],rou:.5},
 enamel:{col:[.82,.105,.012],rou:.42,coat:1,det:'dP',ds:.05,dt:.018},cream:{col:[.80,.77,.685],rou:.36,det:'dP',ds:.03,dt:.03},ink:{col:[.02,.021,.022],rou:.35},chrome:{col:[.86,.86,.86],met:1,rou:.13},key:{col:[.76,.75,.71],met:1,rou:.27,...metal},tag:{col:[.78,.74,.66],rou:.8},lcd:{col:[.006,.007,.008],rou:.16},keycap:{col:[.095,.10,.105],rou:.55,det:'dP',ds:.05,dt:.06},keylight:{col:[.60,.60,.57],rou:.55,det:'dP',ds:.05,dt:.06},keyacc:{col:[.80,.11,.015],rou:.5},tray:{col:[.085,.09,.095],rou:.5,...paint}};
const SPEC={
 'led@panel':{col:[.07,.075,.08],rou:.28,extra:'uniform vec4 uHr;uniform float uTg[9];',un:{uHr,uTg},surf:`{vec2 q=vO.xz-vec2(-138.,133.);float r=length(q);if(r>60.&&r<80.){float h=mod(atan(q.x,q.y)*12./PI+24.,24.);float L=mod(uHr.y-uHr.x+24.,24.),d=mod(h-uHr.x+24.,24.);float k=smoothstep(-.02,.06,d)*(1.-smoothstep(L-.06,L+.02,d));em+=vec3(1.,.80,.50)*k*1.9;col=mix(col,vec3(.8,.6,.4),k);}
  else if(vO.z>205.){int i=int(clamp(floor((vO.x+20.)/27.6+.5),0.,8.));float k=uTg[i];em+=vec3(1.,.80,.50)*k*3.4;}}`},
 'lcd@lid':{defs:{FREE:1},col:[.006,.007,.008],rou:.12,coat:.6,extra:'uniform sampler2D uLcd;uniform float uLcdOn;',un:{uLcd,uLcdOn},surf:'{vec2 q=vec2((vO.x+204.)/408.,(vO.z-22.)/240.);if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.&&vO.y<-.5){vec3 c=texture2D(uLcd,q).rgb;em+=c*c*(.75+.25*c)*1.05*uLcdOn;}}'}};
const WOOD=`{float t=dt.z;col*=1.+t*.55;}`;
const FREEP=/^(drawer|lid|fcap|key|keytag|ringA|ringB)$/; const ROOMP=/^(room|props|globe|duvetN|duvetM|pillowN|pillowM|sock|mug)$/;
export const ROOM={}; const cache={};
export function material(name,part){
  const room=ROOMP.test(part||''),free=FREEP.test(part||''),k=name+(room?'@'+part:free?'@free':''); const sp=SPEC[name+'@'+part]; if(sp){ const kk=name+'@'+part; return cache[kk]=cache[kk]||hw({...sp,name:kk}) } if(cache[k])return cache[k]; const b={...(B[name]||{col:[1,0,1]})}; b.name=k; b.side=b.side===2?THREE.DoubleSide:THREE.FrontSide;
  b.surf=(b.surf||'')+(b.wood?WOOD:'');
  if(room){ const u=ROOM[part]=ROOM[part]||{tRa:val(null),tRb:val(null),tRc:val(null),uRm:val(new THREE.Vector3(1,1,1))}; b.defs={...(b.defs||{}),ROOM:1,HAS_UV1:1}; b.un={...u}; if(name==='plaster'&&part==='room'){ b.un.uRep=REP; b.un.tRep=REPT; b.extra=(b.extra||'')+'uniform float uRep;uniform sampler2D tRep;'; b.surf+='if(uRep>.01&&vP.y>326.&&abs(vP.x)<190.){vec2 q=vec2((vP.x+190.)/380.,(vP.z-737.25)/105.);if(q.y>0.&&q.y<1.)col=mix(col,vec3(.028,.032,.040),texture2D(tRep,q).r*uRep);}' } }
  else if(free)b.defs={...(b.defs||{}),FREE:1};
  else if(b.defs&&b.defs.GRILLE)b.defs={...b.defs,HAS_UV1:1};
  if(name==='opal'){ b.surf+='em+=uCW*uLampG;'; b.extra='uniform float uLampG;'; b.un={...(b.un||{}),uLampG:LAMPG} }
  return cache[k]=hw(b);
}
export const LAMPG=val(9),REP=val(0),REPT=val(null);
export const hall=n=>hw({name:'hall',col:n==='floor'?[.115,.122,.13]:[.42,.43,.44],rou:n==='floor'?.19:.95,det:'dS',ds:n==='floor'?.05:.12,dt:n==='floor'?.0011:.0009,defs:n==='floor'?{HALL:1,FLOOR:1}:{HALL:1}});
