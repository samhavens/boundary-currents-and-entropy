"""Vector figures for the note. Run with uv run --with reportlab diagrams.py."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from math import sin,cos,pi

ink,sub,edge,blue,red,pale = map(HexColor,['#172C40','#496276','#C1CFD5','#006D77','#B54526','#EFF5F4'])
def label(x,y,t,size=9,col=ink,bold=False,anchor='center'):
    c.setFillColor(col)
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    f={'center':c.drawCentredString,'left':c.drawString,'right':c.drawRightString}[anchor]
    f(x,y,t)
def line(x,y,u,v,col=edge,w=1):
    c.setLineWidth(w); c.setStrokeColor(col); c.line(x,y,u,v)
def dot(x,y,col=ink,r=2.5):
    c.setFillColor(col); c.setStrokeColor(col); c.circle(x,y,r,fill=1,stroke=0)
def stroke(p,col,w):
    c.setStrokeColor(col); c.setLineWidth(w);c.drawPath(p)
def head(x,y,a,col):
    p=c.beginPath(); p.moveTo(x,y)
    for q in [a+2.61,a-2.61]: p.lineTo(x+5*cos(q),y+5*sin(q))
    p.close(); c.setFillColor(col); c.drawPath(p,fill=1,stroke=0)

c=canvas.Canvas('crossings.pdf',pagesize=(492,116),invariant=True)
c.setTitle('Two chords before and after quotienting by the period')
c.setLineCap(1); c.setLineJoin(1)
def arch(t):return 78-52*(1-((t-1.5)/1.5)**2)
for j,(lb,unit,lo,hi) in enumerate([(18,58,-.18,4.18),(307,83,-.25,1.75)]):
    def X(x):return lb+unit*(x-lo)
    label(lb,103,('TWO LIFTS' if j==0 else 'ONE PERIOD'),8.7,sub,True,'left')
    left,right=X(lo),X(hi)
    line(left,14,right,14,sub,.9)
    if j:
        c.setDash(2,2)
        for x in [left,right]:line(x,14,x,87,sub,.8)
        c.setDash()
    for i in range(2 if j else 5):
        line(X(i)-10,78,X(i)+10,78,sub,2)
        label(X(i),86,'p'+str(i),9,ink)
        label(X(i),2,str(i),8,sub)
    for i in [0,1]:
        col=(blue,red)[i]
        for shift in ([0,-2,-4] if j else [0]):
            a=i+shift
            start=max(0,lo-a);end=min(3,hi-a)
            if end<=start:continue
            p=c.beginPath();p.moveTo(X(start+a),arch(start))
            for l in range(1,151):
                t=start+(end-start)*l/150
                p.lineTo(X(t+a),arch(t))
            stroke(p,col,1.85)
        if not j: head(X(i+1.5),arch(1.5),i*pi,col)
    for i in range(2 if j else 5):
        dot(X(i),78,ink,2.45)
    if j:
        for x,t in [(0,1),(1,1),(.5,.5),(1.5,.5)]:
            dot(X(x),arch(t),ink,2.35)
    else:
        label(left-6,11,'A',9,sub,True,'right')
        label(right,103,'in units of h',8.6,sub,False,'right')
line(282,7,282,108,edge,.7)
c.showPage();c.save()

c=canvas.Canvas('gluing.pdf',pagesize=(492,94),invariant=True)
c.setTitle('A dual graph for the closed surface of genus four')
c.setLineCap(1);c.setLineJoin(1)
def arc(x,y,dx,dy,u,v,z,w,col=blue):
    p=c.beginPath();p.moveTo(x,y);p.curveTo(dx,dy,u,v,z,w);stroke(p,col,1.8)
pos=[(51,46),(116,46),(159,72),(216,72),(216,20),(159,20)]
for i in range(1,6):
    x,y=pos[i];u,v=pos[1+i%5]
    line(x,y,u,v,red,2.3)
arc(51,46,5,94,5,-2,51,46,red)
for a,b in [(0,1),(2,5),(3,4)]:line(*pos[a],*pos[b],blue,1.8)
for i,(x,y) in enumerate(pos):
    dot(x,y,ink if not i else sub,10.5);label(x,y-3,'P' if not i else 'Q',10,HexColor('#FFFFFF'),True)
line(258,14,258,78,edge,.8)
for col,y,ttl,txt in [(blue,61,'A cuffs','No twist in any metric'),(red,26,'B and C cuffs','Opposite twists in the two X metrics')]:
    line(279,y+4,298,y+4,col,2.2)
    label(308,y+1,ttl,9.5,ink,True,'left')
    label(308,y-11,txt,9.2,sub,False,'left')
c.showPage();c.save()
