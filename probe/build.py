# a copy of the page that watches itself: probe/build.py [src]
import os,re,shutil,subprocess,sys
W='/home/claude/work'; S=sys.argv[1] if len(sys.argv)>1 else W+'/site/src'; D=W+'/probe/src'
shutil.rmtree(D,ignore_errors=True); shutil.copytree(S,D)
def ed(f,*prs):
    s=open(f'{D}/{f}').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f'{D}/{f}','w').write(s)
ed('take.js',("  put(f, i, d) {\n","  put(f, i, d) { const t = performance.now(); this.put0(f, i, d); const P = window.PR; if (P) { const d = performance.now() - t; P.put += d; P.puts++; P.putm = Math.max(P.putm, d) } }\n  put0(f, i, d) {\n"),
 ("  ask(list) {\n","  ask(list) { const t = performance.now(); this.ask0(list); const P = window.PR; if (P) P.ask += performance.now() - t }\n  ask0(list) {\n"))
ed('stage.js',("  pass(jx, jy, blend, w) {\n","  pass(jx, jy, blend, w) { const P = window.PR, g = this.r.getContext(); if (!P) return this.pass0(jx, jy, blend, w); const X = P.ext === undefined ? P.ext = g.getExtension('EXT_disjoint_timer_query_webgl2') : P.ext; let q = null; if (X && P.q.length < 40) { q = g.createQuery(); g.beginQuery(X.TIME_ELAPSED_EXT, q) } const t = performance.now(); this.pass0(jx, jy, blend, w); P.draw += performance.now() - t; P.draws++; if (q) { g.endQuery(X.TIME_ELAPSED_EXT); P.q.push(q) } while (P.q.length && g.getQueryParameter(P.q[0], g.QUERY_RESULT_AVAILABLE)) { const k = P.q.shift(); P.gpu.push(g.getQueryParameter(k, g.QUERY_RESULT) / 1e6); g.deleteQuery(k) } }\n  pass0(jx, jy, blend, w) {\n"))
s=open(D+'/cine.js').read(); m=re.search(r"  draw\(st, c, w\) \{ if \(!this\.got\)",s)
if m: s=s.replace("const u = this.u; u.uD.value = st.S.D; u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy);","const u = this.u; if (window.PR?.plain) { u.uHas.value = 0 } u.uD.value = st.S.D; u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy);")
open(D+'/cine.js','w').write(s)
print('plain switch',s.count('PR?.plain'))
subprocess.run(['node','link.mjs',W+'/probe/out'],cwd=W+'/build',env={**os.environ,'SRC':D},check=True)
h=open(W+'/probe/out/index.html').read(); p=open(W+'/probe/'+(sys.argv[2] if len(sys.argv)>2 else 'probe2.js')).read().replace('</script','<\\/script'); i=h.rfind('</body>'); open(W+'/probe/out/index.html','w').write(h[:i]+'<script>'+p+'</script>'+h[i:])
