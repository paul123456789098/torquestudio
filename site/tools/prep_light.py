import sys; Z=sys.argv[1:]; sys.argv=sys.argv[:1]; sys.path.insert(0,'/home/claude/og/site/tools'); from assets import *
RES={'a1':2048,'a2':2048,'z3':2048,'b1':2048}
for z in Z:
    if z[0]=='m': light(z,cres=128,q=84); continue
    m=pickle.load(open(O+z+'_meta.pkl','rb')); light(z,m['rows'],m['probe'],maxres=RES.get(z,1536))
