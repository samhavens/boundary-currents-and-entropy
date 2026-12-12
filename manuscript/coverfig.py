from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
ink,sub,edge,blue,red,pale = map(HexColor,['#172C40','#496276','#C1CFD5','#006D77','#B54526','#F1F6F6'])
def label(x,y,t,size=9,col=ink,font='Helvetica',anchor='center'):
    c.setFillColor(col);c.setFont(font,size)
    {'center':c.drawCentredString,'left':c.drawString,'right':c.drawRightString}[anchor](x,y,t)
def line(x,y,u,v,col=edge,w=1):
    c.setLineWidth(w); c.setStrokeColor(col); c.line(x,y,u,v)
def dot(x,y,col=ink,r=2.5):
    c.setFillColor(col); c.setStrokeColor(col); c.circle(x,y,r,fill=1,stroke=0)
def vertex(i):
    x=1/i
    return 29+294*x,68+94*x-51*x*x
def lower(t):
    return 29+277*t,68-99*t+51*t*t
def drawP(t): return 29+294*t,68+94*t-51*t*t
c=canvas.Canvas('two-sides.pdf',pagesize=(492,140),invariant=True)
c.setTitle('One cuff and its two boundary arcs, schematic')
c.setLineCap(1); c.setLineJoin(1)
p=c.beginPath()
p.moveTo(29,68)
for i in range(100,0,-1):p.lineTo(*vertex(i))
p.lineTo(375,69)
for j in range(120,-1,-1):p.lineTo(*lower(j/120))
p.close();c.setFillColor(pale);c.drawPath(p,fill=1,stroke=0)
line(323,111,375,69,ink,1.45);line(375,69,306,20,ink,1.45)
p=c.beginPath();p.moveTo(29,68)
for j in range(1,180):p.lineTo(*lower(j/179))
c.setStrokeColor(blue);c.setLineWidth(2);c.drawPath(p)
for i in range(1,61):
    x,y=vertex(i);line(x,y,*vertex(i+1),red,1.8)
    dot(x,y,red,min(2.9,14/i))
line(29,68,*vertex(61),red,1.8)
for x,y in [(29,68),(375,69),(306,20),(323,111)]:dot(x,y,ink,3)
for i,(x,y) in enumerate([(16,64),(310,6),(386,65)]):
    label(x,y,'ABC'[i],12.5,ink,'Times-BoldItalic')
for i in [1,2,3]:
    x,y=vertex(i)
    label(x-2,y+10,'γ',12,ink,'Symbol')
    label(x+4,y+8,str(i),7.5,ink)
label(196,73,'POLYGONAL CHAIN',9,red,'Helvetica-Bold')
label(196,52,'STRICTLY CONVEX ARC',9,blue,'Helvetica-Bold')
line(202,84,216,vertex(2)[1]-1,red,.55)
line(199,46,207,lower(.645)[1]+2,blue,.55)
label(489,114,'SCHEMATIC',8.2,sub,'Helvetica-Bold','right')
label(489,100,'Curvature and',8.8,sub,'Helvetica','right')
label(489,89,'spacing enlarged',8.8,sub,'Helvetica','right')
c.showPage();c.save()
