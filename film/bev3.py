import drop,sys,bpy; from bevtest import *
M=eval(open('bev3.txt').read())
for n,c,r,g,an,kw in M:
    m=drop.metal('t'+n,c,r,g,an,**kw)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and (o.data.materials[0].name=='m_letter' or o.data.materials[0].name.startswith('m_tW')): o.data.materials[0]=m
    shoot(n)
