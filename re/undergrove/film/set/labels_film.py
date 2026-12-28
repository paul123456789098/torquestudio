import asyncio,base64; from playwright.async_api import async_playwright
import functools,http.server,threading
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8131),functools.partial(Q,directory='/home/claude/torquestudio/re/undergrove')); threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://127.0.0.1:8131/tools/labels_film.html')
        for k in range(5):
            await g.evaluate(f'draw({k},{4096 if k==0 else 3072})'); d=await g.evaluate("document.getElementById('c').toDataURL('image/png')"); a=base64.b64decode(d.split(',')[1]); open(f'/home/claude/work/mac/assets/re_undergrove/film/geo/label{k+1}.png','wb').write(a); print(k+1,len(a)//1024,'KB')
        await b.close()
asyncio.run(main())
