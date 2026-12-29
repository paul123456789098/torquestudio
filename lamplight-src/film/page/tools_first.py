# the first picture, taken from the page itself: what the eye sees before the film starts
import sys,subprocess
from playwright.sync_api import sync_playwright
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8130/index.dev.html'
with sync_playwright() as p:
    b=p.chromium.launch(args=A); g=b.new_page(viewport={'width':1520,'height':855},device_scale_factor=2); g.goto(U); g.wait_for_function('window.__f&&__f.st.first',timeout=240000); g.wait_for_timeout(3000)
    g.evaluate("()=>{ for(const q of ['.tqc-bar','.hdr','main','#coin','#first']) document.querySelector(q)?.style.setProperty('display','none','important'); window.__t=2000; window.__gr=0; __f.st.live=2000; __f.st.tmx=__f.st.tmy=0; __f.calm=1; __f.st.mx=__f.st.my=0; __f.SHD.k[2]=0; for(let k=0;k<3;k++) __f.frame(2000) }"); g.wait_for_timeout(300); g.screenshot(path='/tmp/first.png'); b.close()
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','/tmp/first.png','-vf','scale=2400:1350:flags=lanczos:in_range=pc:out_range=pc:out_color_matrix=bt709,format=yuv420p10le','-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range','pc','-c:v','libaom-av1','-still-picture','1','-crf','24','-cpu-used','3','/home/claude/work/film/raw/first.avif'],check=True); import os; print(os.path.getsize('/home/claude/work/film/raw/first.avif')/1e3,'KB')
