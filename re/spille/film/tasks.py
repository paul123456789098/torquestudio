import json
HD=dict(SP_W=2880,SP_H=1620,SP_PC=100,SP_EXR=1)
T=[ # id, file, gpu env, gpu seconds, cpu env
 ('hall','wide.py',dict(HD,SP_S=128,SP_G=1,SP_N=2.4),190,dict(SP_PC=67,SP_S=36)),
 ('mach','hero.py',dict(HD,SP_S=128,SP_G=1,SP_RW='white'),130,dict(SP_PC=67,SP_S=36)),
 ('mach_b','hero.py',dict(HD,SP_PC=50,SP_S=96,SP_RW='black'),40,dict(SP_PC=34,SP_S=28)),
 ('torch_f','torch.py',dict(HD,SP_S=96,SP_M='full',SP_RW='white'),90,dict(SP_PC=67,SP_S=32)),
 ('drums_w','drums.py',dict(HD,SP_S=128,SP_ST='white'),110,dict(SP_PC=67,SP_S=36)),
 ('plates','plates.py',dict(HD,SP_W=3840,SP_H=2160,SP_S=96,SP_LAY=1),130,dict(SP_W=3264,SP_H=1836,SP_PC=100,SP_S=32)),
 ('table_sky','table.py',dict(HD,SP_S=128,SP_M='sky'),110,dict(SP_PC=67,SP_S=36)),
 ('bulbs','bulbs.py',dict(HD,SP_S=160,SP_G=1),130,dict(SP_PC=67,SP_S=40)),
 ('drums_b','drums.py',dict(HD,SP_PC=50,SP_S=96,SP_ST='black'),35,dict(SP_PC=34,SP_S=28)),
 ('torch_a','torch.py',dict(HD,SP_S=64,SP_M='amb',SP_RW='white'),60,dict(SP_PC=50,SP_S=28)),
 ('count_w','count.py',dict(HD,SP_S=128,SP_ST='white'),110,dict(SP_PC=67,SP_S=36)),
 ('count_b','count.py',dict(HD,SP_PC=50,SP_S=96,SP_ST='black'),35,dict(SP_PC=34,SP_S=28)),
 ('paper_w','paper.py',dict(HD,SP_S=128,SP_ST='white',SP_L='bg'),110,dict(SP_PC=67,SP_S=36)),
 ('paper_b','paper.py',dict(HD,SP_PC=50,SP_S=96,SP_ST='black',SP_L='bg'),35,dict(SP_PC=34,SP_S=28)),
 ('paper_h','paper.py',dict(HD,SP_S=64,SP_ST='white',SP_L='head'),40,dict(SP_PC=67,SP_S=24)),
 ('mirror','mirror.py',dict(HD,SP_S=96,SP_ST='black'),90,dict(SP_PC=67,SP_S=28)),
 ('pano','wide.py',dict(SP_W=4096,SP_H=2048,SP_PC=100,SP_EXR=1,SP_S=96,SP_G=1,SP_PANO=1),260,dict(SP_PC=50,SP_S=40)),
 ('knob','count.py',dict(HD,SP_S=128,SP_ST='white',SP_KNOB=1),40,dict(SP_PC=67,SP_S=48)),
 ('table_lamp','table.py',dict(HD,SP_S=128,SP_M='lamp'),110,dict(SP_PC=50,SP_S=32)),
 ('table_scr','table.py',dict(HD,SP_PC=50,SP_S=96,SP_M='scr'),35,dict(SP_PC=34,SP_S=28)),
 ('torch','torch.py',dict(HD,SP_PC=44,SP_S=48,SP_M='grid',SP_RW='white'),250,dict(SP_PC=30,SP_S=20)),
 ('sun','table.py',dict(HD,SP_PC=44,SP_S=36,SP_M='sun',SP_NS=60),400,dict(SP_PC=30,SP_S=16)),
]
VD=dict(SP_W=1620,SP_H=2880,SP_PC=100,SP_EXR=1,SP_V=1)   # the same film for an upright screen
T+=[
 ('hall_v','wide.py',dict(VD,SP_S=112,SP_G=1,SP_N=2.6),180,dict(SP_PC=67,SP_S=32)),
 ('mach_v','hero.py',dict(VD,SP_S=112,SP_G=1,SP_RW='white'),130,dict(SP_PC=67,SP_S=32)),
 ('mirror_v','mirror.py',dict(VD,SP_S=80,SP_ST='black'),80,dict(SP_PC=67,SP_S=24)),
 ('count_v_w','count.py',dict(VD,SP_S=112,SP_ST='white'),110,dict(SP_PC=67,SP_S=32)),
 ('drums_v_w','drums.py',dict(VD,SP_W=1920,SP_H=2160,SP_S=112,SP_ST='white'),120,dict(SP_PC=67,SP_S=32)),
 ('drums_v_b','drums.py',dict(VD,SP_W=1920,SP_H=2160,SP_PC=50,SP_S=80,SP_ST='black'),35,dict(SP_PC=34,SP_S=24)),
 ('mach_v_b','hero.py',dict(VD,SP_PC=50,SP_S=80,SP_RW='black'),40,dict(SP_PC=34,SP_S=24)),
 ('count_v_b','count.py',dict(VD,SP_PC=50,SP_S=80,SP_ST='black'),35,dict(SP_PC=34,SP_S=24)),
 ('knob_v','count.py',dict(VD,SP_S=112,SP_ST='white',SP_KNOB=1),40,dict(SP_PC=67,SP_S=40)),
 ('torch_v_f','torch.py',dict(VD,SP_S=80,SP_M='full',SP_RW='white'),90,dict(SP_PC=67,SP_S=28)),
 ('torch_v_a','torch.py',dict(VD,SP_S=56,SP_M='amb',SP_RW='white'),60,dict(SP_PC=50,SP_S=24)),
 ('torch_v','torch.py',dict(VD,SP_PC=40,SP_S=40,SP_M='grid',SP_RW='white'),220,dict(SP_PC=28,SP_S=16)),
]
# what is still to do on the Mac after the first slot, with measured times: (id, tag, seconds, changes)
D={i:(f,e) for i,f,e,t,c in T}
NEXT=[('hall2','hall',225,dict(SP_N=1.0,SP_S=100)),('count2','count_w',24,{}),('mirror2','mirror',24,{}),('knob2','knob',10,{}),('torch_f2','torch_f',22,{}),('torch_a2','torch_a',19,{}),('pano2','pano',125,dict(SP_S=80,SP_HZ=0)),('count_b2','count_b',12,{}),('drums_b','drums_b',12,{}),('paper_b','paper_b',12,{}),('table_scr','table_scr',12,{}),
 ('mach_v','mach_v',62,{}),('hall_v','hall_v',205,dict(SP_N=1.1,SP_S=96)),('drums_v_w','drums_v_w',34,{}),('count_v_w','count_v_w',22,{}),('mirror_v','mirror_v',20,{}),('torch_v_f','torch_v_f',20,{}),('torch_v_a','torch_v_a',18,{}),('drums_v_b','drums_v_b',12,{}),('mach_v_b','mach_v_b',15,{}),('count_v_b','count_v_b',12,{}),('knob_v','knob_v',10,{}),('torch_v','torch_v',75,{}),('torch2','torch',95,{}),('sun','sun',190,{})]
if __name__=='__main__': json.dump([dict(id=i,file=D[t][0],env={**D[t][1],**x},est=n,tag=t) for i,t,n,x in NEXT],open('bl/todo.json','w'))
