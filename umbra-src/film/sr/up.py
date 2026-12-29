# a developed picture, twice or so as large: tiles through the net, then down to the size that is wanted
import numpy as np,onnxruntime as ort,cv2,os,time
_S={}
def net(name='sr0'):
    if name not in _S: o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get('SRT','2')); _S[name]=ort.InferenceSession(os.path.join(os.path.dirname(os.path.abspath(__file__)),name+'.onnx'),o,providers=['CPUExecutionProvider'])
    return _S[name]
def up(im,w,h,name='sr0',tile=360,pad=12):
    """im: float 0..1 rgb"""
    s=net(name); H,W=im.shape[:2]; out=np.zeros((H*4,W*4,3),np.float32); x=np.pad(im.astype(np.float32),((pad,pad),(pad,pad),(0,0)),mode='reflect')
    for y0 in range(0,H,tile):
        for x0 in range(0,W,tile):
            y1,x1=min(H,y0+tile),min(W,x0+tile); t=x[y0:y1+2*pad,x0:x1+2*pad]; r=s.run(None,{'x':t.transpose(2,0,1)[None]})[0][0].transpose(1,2,0); out[y0*4:y1*4,x0*4:x1*4]=r[pad*4:(y1-y0+pad)*4,pad*4:(x1-x0+pad)*4]
    return np.clip(cv2.resize(out,(w,h),interpolation=cv2.INTER_AREA),0,1)
