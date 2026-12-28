import sys, os, runpy, time
R = os.path.expanduser('~/claude-blend/assets/re_domain'); sys.path.insert(0, R); os.chdir(R)
def go(mod, only=None, *args):
    if only: os.environ['DM_ONLY'] = only
    sys.argv = [mod, *args]; t = time.time(); runpy.run_path(f'{R}/{mod}.py', run_name='__main__'); print('DONE', mod, only, round(time.time()-t, 1))
