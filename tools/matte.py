import sys, time, numpy as np, onnxruntime as ort, cv2, glob, os
m=sys.argv[1]; files=sys.argv[3:]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
so=ort.SessionOptions(); so.intra_op_num_threads=2; s=ort.InferenceSession(f'/home/claude/work/models/{m}.onnx',so,providers=['CPUExecutionProvider']); inp=s.get_inputs()[0].name
S=320 if 'u2net' in m else 1024; mean,std=((.485,.456,.406),(.229,.224,.225)) if 'isnet' not in m else ((.5,.5,.5),(1,1,1))
for f in files:
    o=out+'/'+os.path.basename(f).rsplit('.',1)[0]+'.png'
    if os.path.exists(o): continue
    t=time.time(); im=cv2.imread(f)[:,:,::-1]; x=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA).astype('f4')/255; x=((x-np.array(mean,'f4'))/np.array(std,'f4')).transpose(2,0,1)[None]
    y=s.run(None,{inp:x})[0][0,0]
    if 'BiRef' in m: y=1/(1+np.exp(-y))
    else: y=(y-y.min())/(y.max()-y.min()+1e-6)
    a=cv2.resize((y*255).astype('uint8'),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC); cv2.imwrite(o,a); print(os.path.basename(f),round(time.time()-t,1),flush=True)
