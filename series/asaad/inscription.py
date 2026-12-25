"""Writes the royal title in Musnad (white on black) for the rock texture: 's¹d / mlk s¹bʾ / wḏrydn / wḥḍrmwt / wymnt."""
import os
from PIL import Image,ImageDraw,ImageFilter
P={'S':[[(25,0),(25,45)],[(0,100),(0,45),(50,45),(50,100)]],'B':[[(0,100),(0,0),(50,0),(50,100)]],'A':[[(5,0),(5,24),(28,24),(28,55)],[(0,100),(0,55),(50,55),(50,100)]],'M':[[(50,0),(50,100)],[(50,0),(4,25),(42,50),(4,75),(50,100)]],'H':[[(0,0),(0,50),(50,50),(50,0)],[(25,0),(25,100)]],'N':[[(0,0),(0,50),(50,50),(50,100)]],'T':[[(0,0),(50,100)],[(50,0),(0,100)]],'z':[[(0,0),(50,0),(50,100),(0,100),(0,0)],[(0,50),(50,50)]],
'L':[[(40,100),(40,0),(12,26)]],'K':[[(0,100),(0,45),(50,45),(50,100)],[(0,45),(36,0)]],'D':[[(50,0),(50,100)],[(0,12),(0,88)],[(0,12),(46,50),(0,88)]],'d':[[(0,0),(0,100)],[(50,0),(50,100)],[(0,28),(50,28)],[(0,72),(50,72)]],'|':[[(25,-4),(25,104)]]}
import math
arc=lambda cx,cy,rx,ry,a,b:[(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in [a+(b-a)*i/40 for i in range(41)]]
P['E']=[arc(25,50,24,48,0,2*math.pi)];P['W']=[arc(25,50,25,49,0,2*math.pi),[(25,1),(25,99)]];P['Y']=[arc(25,24,22,23,0,2*math.pi),[(25,47),(25,100)]];P['R']=[arc(4,50,42,50,-math.pi/2,math.pi/2)]
ROWS=['ASED|MLK|SBA','|WdRYDN|WHzRMWT','|WYMNT|']
def make(path,rows):
    W,H=2040,984;im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im)
    for r,row in enumerate(rows):
        x=W-60;y=70+r*300;k=2.2;st=min(78,(W-160)/len(row)/k)
        for c in row:
            x-=st*k
            for l in P[c]:
                q=[(x+a*k,y+b*k) for a,b in l];d.line(q,fill=255,width=25,joint='curve')
                for a,b in(q[0],q[-1]):d.ellipse((a-12,b-12,a+12,b+12),fill=255)
    im.filter(ImageFilter.GaussianBlur(4)).save(path)
if __name__=='__main__':
    B=os.path.dirname(os.path.abspath(__file__))+'/build';os.makedirs(B,exist_ok=True);make(B+'/inscription.png',ROWS);make(B+'/inscription_part.png',['ASED|MLK'])
