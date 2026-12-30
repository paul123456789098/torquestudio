# the phone version used by a finger: real loop, taps, swipes, menu, typing
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import base64, asyncio, sys, io
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
async def main(W=390,H=844,url='http://127.0.0.1:8802/dist/dev.html'):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1,is_mobile=True,has_touch=True); g=await c.new_page(); g.set_default_timeout(400000); E=[]; I=[]
        g.on('pageerror',lambda e: E.append(str(e)[:400])); g.on('console',lambda m: E.append(m.text[:300]) if m.type=='error' else None); await g.goto(url); await g.evaluate('app.boot'); await g.evaluate('()=>{app.lockq=1;app.q=.6;app.todo=null}'); cdp=await c.new_cdp_session(g)
        async def shot(n): q=await cdp.send('Page.captureScreenshot',dict(format='png',captureBeyondViewport=False)); I.append((n,Image.open(io.BytesIO(base64.b64decode(q['data']))).convert('RGB')))   # the screen itself: g.screenshot() cuts by document coordinates and shows bare background while the page moves
        async def mid(sel): return await g.evaluate('s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}',sel)
        async def show(sel,at=.5):
            await g.evaluate('([s,a])=>{const r=document.querySelector(s).getBoundingClientRect();scrollTo(0,scrollY+r.top+r.height/2-innerHeight*a)}',[sel,at]); await g.wait_for_timeout(2600)
        async def swipe(x,y,dy,n=20):   # a finger that really moves: the ready-made gesture of the browser skips its moves when frames are slow
            await cdp.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
            for k in range(1,n+1): await cdp.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x,y=y+dy*k/n)])); await g.wait_for_timeout(16)
            await cdp.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[])); await g.wait_for_timeout(1500)
        async def tap(sel): x,y=await mid(sel); await g.touchscreen.tap(x,y); await g.wait_for_timeout(1900)
        # spin the wheel by a sideways swipe, scroll by an upward one
        r0=await g.evaluate('app.W.ball.rot'); x,y=await mid('#spin'); await cdp.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x-90,y=y+40)]))
        for k in range(12): await cdp.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x-90+k*15,y=y+40)])); await g.wait_for_timeout(30)
        await cdp.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[])); await g.wait_for_timeout(300); print('spin: speed',await g.evaluate('app.pins.spinV'),'turned',await g.evaluate('app.W.ball.rot')-r0,'scrolled',await g.evaluate('scrollY'))
        await swipe(200,640,-500); print('swipe up over the wheel ->',await g.evaluate('scrollY'),'header off',await g.evaluate("document.querySelector('header').className")); await shot('swiped')
        await swipe(200,300,160); await shot('back a bit'); print('header',await g.evaluate("document.querySelector('header').className"))
        await tap('.mn'); await shot('menu'); print('menu',await g.evaluate("[document.querySelector('.mn').getAttribute('aria-expanded'),document.querySelector('header').className]")); await tap('#menu a[href=\"#partners\"]'); await g.wait_for_function('!app.S.own'); await g.wait_for_timeout(1500); await shot('menu > Partners'); print('at',await g.evaluate("[scrollY/app.L.vh,document.querySelector('header').className]"))
        await show('[data-bet=\"both\"]'); await tap('[data-bet=\"both\"]'); await shot('bet on both'); await show('[data-card=\"2\"]'); await tap('[data-card=\"2\"]'); await shot('card turned')
        await show('#nm',.45); await tap('#nm'); await g.keyboard.press('Control+A'); await g.keyboard.type('Casino Uno'); await g.wait_for_timeout(1500); await tap('[data-dye=\"1\"]'); await g.wait_for_timeout(1500); await shot('typed and dyed')
        await show('[data-q=\"3\"]',.2); await tap('[data-q=\"3\"]'); await g.wait_for_timeout(1200); await shot('question 4')
        await show('.fields',.5); await tap('[data-field=\"smart\"]'); await shot('field tapped'); x,y=await mid('.rack i:nth-child(5)'); u,v=await mid('[data-field=\"land\"]'); await cdp.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
        for k in range(1,13): await cdp.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x+(u-x)*k/12,y=y+(v-y)*k/12)])); await g.wait_for_timeout(40)
        await shot('chip in the air'); await cdp.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[])); await g.wait_for_timeout(1500); await shot('chip put down'); print('mail',await g.evaluate("document.querySelector('#mail').href")); print('errors',E); await b.close()
        w,h=I[0][1].size; n=len(I); k=min(1,2000/(n*(w+8))) if n<=8 else 2000/(((n+1)//2)*(w+8)); cols=n if n<=8 else (n+1)//2; S=Image.new('RGB',(2000,(int(h*k)+20)*(-(-n//cols))),(70,70,70)); D=ImageDraw.Draw(S)
        for i,(t,im) in enumerate(I): X=int((i%cols)*(w+8)*k); Y=(i//cols)*(int(h*k)+20); S.paste(im.resize((int(w*k),int(h*k)),Image.LANCZOS),(X,Y+18)); D.text((X+3,Y+3),t,fill=(255,255,0))
        S.save(TMP+'/tap.jpg',quality=88); print(S.size)
asyncio.run(main())
