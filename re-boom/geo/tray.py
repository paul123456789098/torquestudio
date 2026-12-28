import sys;sys.path.insert(0,'.')
from lib import *
from objects import METAL,ENAMEL,GOLD,GOLDF,WHITE,COVER,LED,BODY,INLAY,OUT
from shapely.geometry import Point
PITCH=1.20;RP=.437;S=3*PITCH+.34;H=.42
def tray():
    sh=rrect(S,S,.46,48)
    for i in(-1,0,1):
        for j in(-1,0,1): sh=sh.difference(Point(i*PITCH,j*PITCH).buffer(.492,quad_segs=48))
    m=Mesh();h=H;rb=.030
    # outer wall and holes share one profile; holes get the same polished rim
    prof=[line(METAL,0,h-.10,0,h-rb*.5,1),arc(METAL,rb*.5,h-rb*.5,rb*.5,180,90,6),line(METAL,rb*.5,h,.030,h),arc(METAL,.030,h-.005,.005,90,0,3),line(METAL,.035,h-.005,.0355,h-.020),arc(ENAMEL,.0355+.022,h-.020-.0135,.0262,148,92,8)]
    for rs in rings(sh,ang=3,maxlen=.25):
        for q,(P,nx) in enumerate(rs): sweep(m,P,nx,prof)
        cap(m,rs,prof[-1][1][-1][0],prof[-1][1][-1][1],ENAMEL)
    # outer body below the lip: shadow gap, then satin plinth
    o=rings(rrect(S,S,.46,48),ang=3,maxlen=.25)[0][0]
    sweep(m,o[0],o[1],[line(METAL,.022,h-.10,0,h-.10),line(METAL,.022,h-.125,.022,h-.10),line(METAL,-.02,h-.125,.022,h-.125),arc(METAL,0,h-.145,.02,180,90,4),line(METAL,-.02,.03,-.02,h-.145),arc(METAL,.01,.03,.03,270,180,5)])
    # pockets
    pk=[rline(METAL,.492,h-.10,.492,h-.013),(LED,np.array([[.492,h-.030,0,1],[.470,h-.030,0,1]])),rline(METAL,.470,h-.030,.470,h-.008),rarc(METAL,.462,h-.008,.008,0,90,3),rline(METAL,.462,h,.448,h),rarc(METAL,.448,h-.011,.011,90,180,4),
        rline(METAL,RP,h-.011,RP,h-.185),rarc(METAL,RP-.014,h-.171,.014,360,270,4,True),(GOLDF,np.array([[RP-.014,h-.185,0,1],[.2,h-.185,0,1],[1e-4,h-.185,0,1]]))]
    pk[0]=(METAL,np.array([[.492,h-.030,-1,0],[.492,h-.013,-1,0]]))
    pk[6]=(METAL,np.array([[RP,h-.011,-1,0],[RP,h-.171,-1,0]]))
    k=Mesh();revolve(k,pk,128)
    for i in(-1,0,1):
        for j in(-1,0,1): m.merge(k,trans(i*PITCH,j*PITCH,0))
    m.save(OUT+'tray.npz')
def gland():
    """cable gland for the cord, axis +Y, mouth at y=0 going up into the tray"""
    m=Mesh();L=rline;A=rarc
    pr=[L(METAL,.09,.0,.118,.0),A(METAL,.118,.012,.012,-90,0,4),L(METAL,.130,.012,.130,.055),A(METAL,.118,.055,.012,0,90,4),L(METAL,.118,.067,.112,.067),L(METAL,.112,.067,.112,.09),L(METAL,.112,.09,.150,.09),A(METAL,.150,.102,.012,-90,0,4),L(METAL,.162,.102,.162,.20),A(METAL,.150,.20,.012,0,90,4),L(METAL,.150,.212,.10,.212)]
    revolve(m,pr,6*24);revolve(m,[L(GOLD,.09,.06,.09,.0)],96)
    o=Mesh();o.merge(m,rot('x',-90));o.save(OUT+'gland.npz')
if __name__=='__main__': tray();gland()
