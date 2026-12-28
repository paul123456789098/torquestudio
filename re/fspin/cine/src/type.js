/* Type on a canvas. Safari has no way to ask a canvas for a wide letter, so each width is a family of its own there:
   the same file, its width axis held at one value. */
const FAM={normal:'Hub',expanded:'HubX','semi-expanded':'HubM'},W={HubX:'125%',HubM:'112.5%'};
export async function widths(){let src='';for(const s of document.styleSheets)for(const r of s.cssRules)if(r instanceof CSSFontFaceRule&&/^["']?Hub["']?$/.test(r.style.getPropertyValue('font-family')))src=r.style.getPropertyValue('src');
  await Promise.all(Object.entries(W).map(async([n,w])=>{const f=new FontFace(n,src,{weight:'200 900',stretch:w});document.fonts.add(await f.load())}))}
export function typ(g,w,s,st='normal',ls=0){g.font=`${w} ${s}px ${FAM[st]}`;if('letterSpacing'in g)g.letterSpacing=ls+'px'}
