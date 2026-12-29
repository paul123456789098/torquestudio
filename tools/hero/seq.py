# his film with more moments in it: he puts the glasses on by himself, and takes them off under the hand of the visitor
import numpy as np
S=[]   # (from, to, share); 'S' is the photograph with the glasses on
for i in range(0,21): S+=[(i,i+1,k/2) for k in range(2)]
for i in range(21,48): S+=[(i,i+1,k/4) for k in range(4)]
for i in range(48,79): S+=[(i,i+1,k/2) for k in range(2)]
for i in range(79,90): S+=[(i,i+1,k/4) for k in range(4)]
n=24; S+=[(90,'S',float(1-(1-k/n)**2.0)) for k in range(n)]+[('S','S',0.)]
MARK=dict(calm=0,rise=42,on=42+108,hands=42+108+62,rest=42+108+62+44,end=len(S)-1)
if __name__=='__main__': print(len(S),MARK)
