// printed text: every .k element is drawn into page tiles, so glass, light and shadow act on real type
export function makeInk(K,TH=320){const gl=K.gl;let items=[],W=0,dpr=1,cv=document.createElement('canvas'),c=cv.getContext('2d',{alpha:false});const pool=[],map=new Map();let maxY=0;const LS='letterSpacing' in c;
  function collect(vw,d){W=vw;dpr=d;items=[];const sy=scrollY,els=document.querySelectorAll('.k');const R=document.createRange(),fm=new Map();
    for(const el of els){if(!el.offsetParent&&getComputedStyle(el).display==='none')continue;const cs=getComputedStyle(el),fs=parseFloat(cs.fontSize),font=cs.fontWeight+' '+fs+'px HG',ls=cs.letterSpacing==='normal'?'0px':cs.letterSpacing,ch=el.classList.contains('b')?1:el.classList.contains('g')?2:0;
      let m=fm.get(font);if(!m){c.font=font;const t=c.measureText('Hx');m={a:t.fontBoundingBoxAscent,d:t.fontBoundingBoxDescent};fm.set(font,m)}
      const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){if(n.parentElement!==el&&n.parentElement.closest('.k')!==el)continue;const s=n.data,re=/\S+/g;let w,cur=null;while(w=re.exec(s)){R.setStart(n,w.index);R.setEnd(n,w.index+w[0].length);const rs=R.getClientRects();if(!rs.length)continue;let off=0;
            if(rs.length===1||w[0].length<2){const r=rs[0];if(cur&&Math.abs(cur.t-r.top)<2){cur.s+=' '+w[0]}else{if(cur)items.push(cur);cur={s:w[0],x:r.left,t:r.top,h:r.height,font,ls,ch,m}}}
            else{// word broken over lines (hyphen)
              if(cur){items.push(cur);cur=null}let a=0;for(const r of rs){let b=a+1;for(;b<=w[0].length;b++){R.setStart(n,w.index+a);R.setEnd(n,w.index+b);if(R.getClientRects().length>1)break}items.push({s:w[0].slice(a,b-1||undefined),x:r.left,t:r.top,h:r.height,font,ls,ch,m});a=b-1}}}
          if(cur)items.push(cur)}}
    for(const i of items){i.y=i.t+sy;i.b=i.y+(i.h-i.m.a-i.m.d)/2+i.m.a}items.sort((a,b)=>a.y-b.y);maxY=Math.ceil(document.documentElement.scrollHeight/TH);
    cv.width=Math.round(W*dpr);cv.height=TH*dpr;for(const t of pool)gl.deleteTexture(t.tex.t);pool.length=0;map.clear()}
  function draw(k){const y0=k*TH;c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-over';c.fillStyle='#000';c.fillRect(0,0,cv.width,cv.height);c.setTransform(dpr,0,0,dpr,0,-y0*dpr);c.globalCompositeOperation='lighter';c.textBaseline='alphabetic';c.fontKerning='normal';let any=false;
    for(const i of items){if(i.y+i.h*1.4<y0)continue;if(i.y-i.h*.4>y0+TH)break;any=true;c.font=i.font;c.letterSpacing=i.ls;c.fillStyle=i.ch===0?'#f00':i.ch===1?'#0f0':'#00f';if(LS||i.ls==='0px'){c.fillText(i.s,i.x,i.b)}else{const l=parseFloat(i.ls);for(let k=0;k<i.s.length;k++)c.fillText(i.s[k],i.x+c.measureText(i.s.slice(0,k+1)).width-c.measureText(i.s[k]).width+l*k,i.b)}}return any}
  const empty=K.tex(4,4,'RGBA8','RGBA','UNSIGNED_BYTE',new Uint8Array(64),{near:1});
  function get(k,now=true){let t=map.get(k);if(t){t.u=performance.now();return t}if(!now)return null;if(k<0||k>=maxY)return{tex:empty};
    const any=draw(k);if(!any){t={tex:empty,k,u:1e15};map.set(k,t);return t}
    let slot=null;if(pool.length<11){slot={tex:K.tex(cv.width,cv.height,'RGBA8','RGBA','UNSIGNED_BYTE',null)};pool.push(slot)}else{slot=pool.reduce((a,b)=>a.u<b.u?a:b);map.delete(slot.k)}
    gl.bindTexture(gl.TEXTURE_2D,slot.tex.t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,cv);slot.k=k;slot.u=performance.now();map.set(k,slot);return slot}
  return{collect,get,TH,has:k=>map.has(k)||k<0||k>=maxY,get max(){return maxY}}}
