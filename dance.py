# Function Dance
# A stick figure whose arms are
# the graph of each equation.
# fx-9750GIII (128x64 screen)
from casioplot import *

# Bigger = slower. Tune on calculator.
DELAY=1500
LOOPS=2
K=(0,0,0)
W,H=128,64

def cr(x):
  # cube root that works for x<0
  if x<0:
    return -((-x)**(1/3))
  return x**(1/3)

# label, f(x), head x list,
# px per x unit, px per y unit, y0 row
M=(
("y=1",lambda x:1,(0,),16,8,32),
("y=x^2",lambda x:x*x,(0,),16,8,32),
("y=-x^2",lambda x:-x*x,(0,),16,8,24),
("y=-x^3",lambda x:-x**3,(0,),16,8,32),
("y=x^4",lambda x:x**4,(0,),16,8,32),
("y=-x^4",lambda x:-x**4,(0,),16,8,24),
("y=x^5",lambda x:x**5,(0,),16,8,32),
("y=-x^5",lambda x:-x**5,(0,),16,8,32),
("y=x^6",lambda x:x**6,(0,),16,8,32),
("y=x^(1/3)",cr,(0,),16,8,32),
("y=-x^(1/3)",lambda x:-cr(x),(0,),16,8,32),
("y=x^(2/5)",lambda x:abs(x)**0.4,(0,),16,8,32),
("y=x^2-2",lambda x:x*x-2,(0,),16,6,26),
("y=2-x^2",lambda x:2-x*x,(0,),16,6,34),
("y=x^3-3x",lambda x:x**3-3*x,(0,),16,6,32),
("y=3x-x^3",lambda x:3*x-x**3,(0,),16,6,32),
("y=(x-2)(x+2)",lambda x:(x-2)*(x+2),(-2,2),14,4,32),
("y=x^4-4x^2",lambda x:x**4-4*x*x,(0,),16,4,26),
("y=4x^2-x^4",lambda x:4*x*x-x**4,(0,),16,4,38),
("y=(x^2-2)^2",lambda x:(x*x-2)**2,(0,),16,4,40),
("y=x(x-2)(x+2)",lambda x:x*(x-2)*(x+2),(-2,0,2),16,3,32),
("y=x^5-5x^3+4x",lambda x:x**5-5*x**3+4*x,(0,),20,3,32),
("y=-x^5+5x^3-4x",lambda x:-x**5+5*x**3-4*x,(0,),20,3,32),
("y=2x^2-1",lambda x:2*x*x-1,(0,),24,8,26),
("y=(x^2-1)(x^2-9)",lambda x:(x*x-1)*(x*x-9),(-3,-1,1,3),14,1,28),
("y=4x^3-3x",lambda x:4*x**3-3*x,(-0.866,0,0.866),40,8,32),
("y=4x^3-3x",lambda x:4*x**3-3*x,(0,),40,8,32),
("y=3x-4x^3",lambda x:3*x-4*x**3,(0,),40,8,32),
("y=8x^4-8x^2+1",lambda x:8*x**4-8*x*x+1,(0,),44,8,34),
("y=-8x^4+8x^2-1",lambda x:-8*x**4+8*x*x-1,(0,),44,8,26),
("y=16x^5-20x^3+5x",lambda x:16*x**5-20*x**3+5*x,(0,),48,8,32),
("y=-16x^5+20x^3-5x",lambda x:-16*x**5+20*x**3-5*x,(0,),48,8,32),
("T6(x)",lambda x:32*x**6-48*x**4+18*x*x-1,(0,),52,8,26),
("y=x(x^2-2.25)(x^2-9)",lambda x:x*(x*x-2.25)*(x*x-9),(-3,-1.5,0,1.5,3),15,1,30),
)

def px(x,y):
  if 0<=x<W and 0<=y<H:
    set_pixel(x,y,K)

def line(x0,y0,x1,y1):
  dx=abs(x1-x0)
  dy=-abs(y1-y0)
  sx=1 if x0<x1 else -1
  sy=1 if y0<y1 else -1
  e=dx+dy
  n=0
  while n<200:
    px(x0,y0)
    if x0==x1 and y0==y1:
      break
    e2=2*e
    if e2>=dy:
      e+=dy
      x0+=sx
    if e2<=dx:
      e+=dx
      y0+=sy
    n+=1

def graph(f,xs,ys,oy):
  last=None
  for c in range(W):
    try:
      y=f((c-64)/xs)
      r=int(oy-y*ys+0.5)
      if r<-40:
        r=-40
      if r>H+40:
        r=H+40
    except:
      last=None
      continue
    if last is not None and (0<=r<H or 0<=last<H):
      line(c-1,last,c,r)
    else:
      px(c,r)
    last=r

def head(x,y):
  for p in ((-1,-2),(0,-2),(1,-2),(2,-1),(2,0),
            (2,1),(1,2),(0,2),(-1,2),(-2,1),
            (-2,0),(-2,-1)):
    px(x+p[0],y+p[1])
  px(x-1,y-1)
  px(x+1,y-1)

def legs(x,y,pose):
  # y = hip row
  if pose==0:
    line(x,y,x-3,y+6)
    line(x,y,x+3,y+6)
  elif pose==1:
    line(x,y,x-3,y+3)
    line(x-3,y+3,x-3,y+6)
    line(x,y,x+3,y+3)
    line(x+3,y+3,x+3,y+6)
  elif pose==2:
    line(x,y,x-2,y+6)
    line(x,y,x+5,y+3)
  else:
    line(x,y,x+2,y+6)
    line(x,y,x-5,y+3)

def figure(x,y,pose):
  head(x,y)
  line(x,y+3,x,y+9)
  legs(x,y+9,pose)

def frame(i,m):
  t,f,hs,xs,ys,oy=m
  clear_screen()
  for c in range(0,W,2):
    px(c,oy)
  for r in range(0,H,2):
    px(64,r)
  graph(f,xs,ys,oy)
  pose=i%4
  if len(hs)>1:
    pose=1
  for hx in hs:
    try:
      hy=f(hx)
    except:
      hy=0
    figure(int(64+hx*xs+0.5),int(oy-hy*ys+0.5),pose)
  draw_string(0,0,t,K,"small")
  show_screen()

def wait():
  for i in range(DELAY):
    pass

def run():
  for n in range(LOOPS):
    for i in range(len(M)):
      frame(i,M[i])
      wait()
  clear_screen()
  draw_string(22,24,"Thanks for",K,"medium")
  draw_string(26,38,"watching!",K,"medium")
  show_screen()
