// in the single file ASSETS is a map name -> base64; in development it is fetched
export async function asset(n) { const A = window.__A; if (A && A[n]) { const r = await fetch('data:application/octet-stream;base64,' + A[n]); return r.arrayBuffer(); } return (await fetch((window.__base || '/r/') + n)).arrayBuffer(); }
