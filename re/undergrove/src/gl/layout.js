/* the world, in millimetres. d = depth from the top of the can, world y = H - d. "macro" is the long version you scroll through, "true" is the real can */
import {clamp,ss,lerp} from './core.js';
import {H} from './can.js';
export const MAC={top:-1.6,plants:39.6,fibre:118,water:40,days:66,tailTop:151.5,soilEnd:160,level:172,end:273.2,bottom:272};
export const TRU={soilEnd:112,level:118.5,bottom:H};
/* nine slices of equal weight: radius runs from 18.5 to 13, thickness follows 6.35 cm3 */
const r0=18.5,r1=13; export const SL=[]; { let y=0; const L=74.6; const r=t=>r0+(r1-r0)*t/L; for(let i=0;i<9;i++){ let h=6; for(let k=0;k<30;k++){ const a=r(y),b=r(y+h); h+= (6350-Math.PI*h/3*(a*a+a*b+b*b))/(Math.PI*b*b); } SL.push({y,h,a:r(y),b:r(y+h),c:y+h/2}); y+=h; } SL.len=y; }
export const CROWN=33.5, ROOT0=40;      /* where the shoulder starts and where the first cut is, both layouts */
export const GAP=4.55;
