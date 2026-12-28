from mksky import *
x=make('sunset',9.0,-14,(2.1,.86,.34),[(2700,3700,5600,.585,.0085,.40,1,1.45,.63,.22),(7400,7800,15000,.60,.0016,.25,.5,2.8,.4,.2)],dust=3.0,k=.15,disc=90,steps=44)
c=x[:, 6144//2-1100:6144//2+1100][500:]; y=grade.film(cv2.resize(c,(1000,int(1000*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA),-.7,grain=.3); grade.save(y,'out/v.jpg')
