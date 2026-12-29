# the whole page: pg.py prefix W H "y1,y2,..." [dpr] [js before each]
import asyncio,sys,time
sys.path.insert(0,'/home/claude/work/film')
import guard;guard.tame();guard.wait()
from playwright.async_api import async_playwright
async def main(pre,w,h,ys,dpr=1.,extra='',only=''):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr);pg=await c.new_page();log=[]
        pg.on('console',lambda m: log.append(m.type+' '+m.text[:1200]) if 'ReadPixels' not in m.text else None);pg.on('pageerror',lambda e: log.append('ERR '+str(e)[:1500]))
        t=time.time();await pg.goto(__import__('os').environ.get('URL','http://localhost:8300/index.html')+'?test'+__import__('os').environ.get('QS','')+'&dpr='+str(dpr)+(f'&only={only}' if only else ''))
        try: await pg.wait_for_function('window.__all',timeout=240000)
        except Exception as e: log.append('timeout')
        print('ready',round(time.time()-t,1))
        for y in ys.split(','):
            n=y.replace('@','_');yy,_,tt=y.partition('@')
            try:
                t=time.time();await pg.evaluate(f"(()=>{{{extra};window.__at({yy},{(tt.split('x')[0] or 3) if tt else 3},{tt.split('x')[1] if 'x' in tt else 6},{tt.split('x')[2] if tt.count('x')>1 else .02})}})()");await pg.screenshot(path=f'{pre}{n}.png');print(y,round(time.time()-t,1),'s')
            except Exception as e: log.append('JS '+str(e)[:800]);break
        for l in log[:24]: print(l)
        await b.close()
a=sys.argv;asyncio.run(main(a[1],int(a[2]),int(a[3]),a[4],float(a[5]) if len(a)>5 else 1.,a[6] if len(a)>6 else '',a[7] if len(a)>7 else ''))
