// every file sits in the page itself: <script type="x/b" id="a:name">base64</script>; in development it comes from the folder
const dev=!!window.__DEV,alt=dev&&/[?&]alt/.test(location.search);
export async function bytes(n,keep=false){if(dev)return new Uint8Array(await(await fetch(alt&&n.endsWith('.avif')?'alt/'+n.replace('.avif','.webp'):'assets/'+n)).arrayBuffer());const e=document.getElementById('a:'+n);if(!e)throw new Error('no '+n);const s=e.textContent;if(!keep&&!n.startsWith('c_')){e.textContent='';e.remove()}
  if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);return new Uint8Array(await(await fetch('data:application/octet-stream;base64,'+s)).arrayBuffer())}
export const json=async n=>JSON.parse(new TextDecoder().decode(await bytes(n)));
const MIME={avif:'image/avif',webp:'image/webp',png:'image/png',jpg:'image/jpeg'};
export async function bitmap(n){const b=new Blob([await bytes(n)],{type:alt&&n.endsWith('.avif')?'image/webp':MIME[n.split('.').pop()]});try{return await createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'})}catch{const i=new Image();i.src=URL.createObjectURL(b);await i.decode();return i}}
