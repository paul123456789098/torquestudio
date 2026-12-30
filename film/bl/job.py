# one item of the shooting list, on the Mac: CFG has shot, keys, w, spp, thr, kind. leaves name/<key>.exr, <key>.npy (camera) and <key>.done
import sys,os
_H=CFG['home'] if 'CFG' in globals() else '/home/claude/og/film/bl/'
for _m in ('fl','shots','green'): sys.modules.pop(_m,None)
if _H not in sys.path: sys.path.insert(0,_H)
import importlib, shots; importlib.reload(shots); from shots import *
def one(cfg):
    out=cfg['out']; os.makedirs(out,exist_ok=True); W=cfg.get('w',2560); H=round(W*827/1512/2)*2; kind=cfg.get('kind','full'); built=None
    for k in cfg['left']:
        t0=time.time()
        if t0-cfg['t0']>cfg['budget']-cfg.get('need',45): break
        shot,t=(cfg['shot'],0. if '@' in k else float(k)) if 'shot' in cfg else ('bay%s'%k,0.); 
        if built!=(shot if 'shot' in cfg else k):
            sc=setup(W,H,cfg.get('spp',128),cfg.get('thr',.015),cfg.get('bounces',8)); reset(); vl=bpy.context.view_layer
            for q in ('normal','diffuse_color','diffuse_indirect','diffuse_direct','position','z','combined'): 
                if hasattr(vl,'use_pass_'+q): setattr(vl,'use_pass_'+q,q=='combined')   # what the item before has asked for is not carried along
            pf=bool(cfg.get('proof')); build(shot,not pf,kind,cfg); built=shot if 'shot' in cfg else k; g_='hall' if shot[:4]=='hall' else 'well' if shot[:4]=='well' else shot
            if g_ in('hall','slit','well','court') and not cfg.get('bare'): garden(g_,pf)
        cs,ct=(k.split('@') if '@' in k else (shot,t)); p,d,f,*sv=cams(cs,float(ct)); cs[:4]=='well' and aim(*sunw(.96 if cs=='wellx' else float(ct))); ov=cfg.get('ov',1.); f=2*math.degrees(math.atan(math.tan(math.radians(f)/2)*ov)); sv=[(sv[0] if sv else 0)/ov]; o=cam(p,Vector(p)+d,f,0.,(0,sv[0])); o.data.clip_start=13.5 if cs=='wellv' else o.data.clip_start   # the wall of the well has no door here, the page cuts it
        b=cfg.get('border',{}).get(k); sc.render.use_border=bool(b)
        if b: sc.render.use_crop_to_border=False; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=b
        if cfg.get('gbuf'): passes('normal','diffuse_color')
        if kind in('ind','lamp'): passes('diffuse_indirect','diffuse_color','position')
        render(out+k+'.exr',True); np.save(out+k+'.npy',np.array(o.matrix_world)); json.dump(dict(f=math.tan(math.radians(f)/2),s=sv[0] if sv else 0),open(out+k+'.json','w')); open(out+k+'.done','w').write('%.1f'%(time.time()-t0)); bpy.data.objects.remove(o); cfg['need']=max(12.,(time.time()-t0)*1.15)
        print('KEY',cfg['name'],k,'%.1f s'%(time.time()-t0),flush=True)
if 'CFG' in globals(): one(CFG)
