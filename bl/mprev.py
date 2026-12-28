import sys; from zones import *
import maq
which=sys.argv[1].split(',') if len(sys.argv)>1 else [n for n,_ in maq.ALL]; W=int(sys.argv[2]) if len(sys.argv)>2 else 640; spp=int(sys.argv[3]) if len(sys.argv)>3 else 24; ang=float(sys.argv[4]) if len(sys.argv)>4 else 28
fl=[]
for n,f in maq.ALL:
    if n not in which: continue
    reset(); gpu(spp); s,r=f(); S=Soup(); a=math.radians(180+ang); R_=np.array([[math.cos(a),0,-math.sin(a)],[0,1,0],[math.sin(a),0,math.cos(a)]]); S.merge(s,R_,(XM,YB+.030,-16.38)); S.blender(n)
    F=YT-2.5; mesh('bt',[(XM+4,YB,-17.16),(XM-4,YB,-17.16),(XM-4,YB,-15.6),(XM+4,YB,-15.6)],[(0,1,2,3)],M('oakX')); mesh('bf',[(XM+4,F,-17.16),(XM-4,F,-17.16),(XM-4,YB,-17.16),(XM+4,YB,-17.16)],[(0,1,2,3)],M('cast')); mesh('bw',[(XM+4,F,-15.1),(XM-4,F,-15.1),(XM-4,YT+2,-15.1),(XM+4,YT+2,-15.1)],[(0,1,2,3)],M('board'))
    sun(196,17.5,6.3,(1,.755,.50)); sky(196,17.5,.085); camera((XM,EB,ZC),(XM,EB,0),40,shift_y=-.30,rx=int(W*1.12),ry=W); bpy.context.scene.camera.data.lens*=1.0; render(f'mq_{n}',100,spp,exposure=.75); fl.append(f'{OUT}/mq_{n}.jpg')
from PIL import Image
im=[Image.open(q) for q in fl]; c=Image.new('RGB',(im[0].width*min(3,len(im)),im[0].height*((len(im)+2)//3)))
for k,i in enumerate(im): c.paste(i,((k%3)*i.width,(k//3)*i.height))
c.save(f'{OUT}/mq.jpg',quality=90); print('SHEET',c.size)
