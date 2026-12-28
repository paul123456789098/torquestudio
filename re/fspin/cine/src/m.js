export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,sm=t=>{t=cl(t);return t*t*t*(t*(t*6-15)+10)},s2=t=>{t=cl(t);return t*t*(3-2*t)},seg=(x,a,b)=>cl((x-a)/(b-a)),TAU=2*Math.PI;
// row-major 4x4 the way Blender writes them
export const mul=(m,v)=>m.map(r=>r[0]*v[0]+r[1]*v[1]+r[2]*v[2]+r[3]*(v[3]??1));
export function inv(m){const a=m.map((r,i)=>[...r,...[0,1,2,3].map(j=>i===j?1:0)]);for(let i=0;i<4;i++){let p=i;for(let r=i+1;r<4;r++)if(Math.abs(a[r][i])>Math.abs(a[p][i]))p=r;[a[i],a[p]]=[a[p],a[i]];const d=a[i][i];for(let c=0;c<8;c++)a[i][c]/=d;for(let r=0;r<4;r++)if(r!==i){const f=a[r][i];for(let c=0;c<8;c++)a[r][c]-=f*a[i][c]}}return a.map(r=>r.slice(4))}
export const col=m=>new Float32Array([0,1,2,3].flatMap(c=>[0,1,2,3].map(r=>m[r][c])));
