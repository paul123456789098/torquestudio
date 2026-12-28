exec(compile(open(SRC0+'/scene.py').read(),'scene','exec'))
clear(); M=materials(); wheel(M); table(M); studio(M); world()
camera((.0,-1.78,1.02),(0,-.10,.02),52,5.6); render('look1_hero',1134,620,128)
camera((-.30,-.62,.40),(-.02,-.10,.10),50,5.6); render('look1_near',900,620,128)
