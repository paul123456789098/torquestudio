"""relief of the coin: rim, beads, words, emblem"""
import json,base64,re,math
from playwright.sync_api import sync_playwright
from PIL import Image
S='/home/claude/work/site/'
L=json.load(open(S+'src/logo.json')); ic=re.sub(r'<rect[^>]*/>','',L['icon']); ic=re.sub(r' fill="[^"]*"','',ic); f=base64.b64encode(open(S+'assets/hub.woff2','rb').read()).decode()
dots="".join(f'<circle cx="{512+452*math.cos(i*6.28318/96):.1f}" cy="{512+452*math.sin(i*6.28318/96):.1f}" r="7.5" fill="#bbb"/>' for i in range(96))
h=f'''<style>@font-face{{font-family:Hub;src:url(data:font/woff2;base64,{f}) format("woff2");font-weight:200 900;font-stretch:75% 125%}}body{{margin:0;background:#000}}text{{font:760 74px Hub;font-stretch:125%;letter-spacing:9px;fill:#fff}}</style><svg width="1024" height="1024" viewBox="0 0 1024 1024"><rect width="1024" height="1024" fill="#000"/><circle cx="512" cy="512" r="488" fill="none" stroke="#fff" stroke-width="34"/><circle cx="512" cy="512" r="324" fill="none" stroke="#aaa" stroke-width="9"/>{dots}<defs><path id="a" d="M 512 512 m -362 0 a 362 362 0 1 1 724 0"/><path id="b" d="M 512 512 m -418 0 a 418 418 0 1 0 836 0"/></defs><text text-anchor="middle"><textPath href="#a" startOffset="50%">HOLD TO WIN</textPath></text><text text-anchor="middle"><textPath href="#b" startOffset="50%">HOLD TO WIN</textPath></text><g fill="#fff" transform="translate(272,283) scale(2.6)">{ic}</g></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1024,'height':1024}); g.set_content(h); g.wait_for_timeout(600); g.screenshot(path='coin.png'); b.close()
Image.open('coin.png').convert('L').save('coin.png')
