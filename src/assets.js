// in the single file the binaries sit in window.__A as base64; in development they are fetched
const bytes = b => { if (Uint8Array.fromBase64) return Uint8Array.fromBase64(b).buffer; const s = atob(b), a = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) a[i] = s.charCodeAt(i); return a.buffer; };
export async function asset(n) { const A = window.__A; if (A && A[n]) return bytes(A[n]); return (await fetch((window.__base || '/r/') + n)).arrayBuffer(); }
