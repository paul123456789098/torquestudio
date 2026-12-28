# first test on the card: time and look at full size
import os; os.environ.update(W='2560',S='96',O=OUTF+'/t010_hero.exr'); GO=True
exec(compile(open(FILM+'/bl/hero.py').read().replace("os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else ",""),'hero','exec'))
if left()>200:
    c=bpy.context.scene.camera; c.data.shift_x=0; c.data.shift_y=0; c.data.lens=100; aim(c,(9,-40,17),(-.3,-3,9.8)); c.data.dof.aperture_fstop=.04; c.data.dof.focus_distance=(Vector((-.8,-4.3,9.8))-Vector((9,-40,17))).length; shoot(OUTF+'/t010_macro.exr',multi=False)
