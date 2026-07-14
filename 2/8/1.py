import cv2
import numpy as np
import time
img=np.zeros((600,900,3),np.uint8)
def earth_reset():
    img = np.zeros((600,900,3),np.uint8)
def sun():
    su=cv2.circle(img,(800,100),50,(100,250,255),-1)
    su=cv2.circle(img,(800,100),40,(50,150,255),-1)
    su=cv2.circle(img,(800,100),30,(0,100,255),-1)
    su=cv2.circle(img,(800,100),20,(0,0,255),-1)
def sky():
    sk=cv2.rectangle(img,(0,0),(900,300),(255,200,150),-1)
def cloud(x):
    cloud=cv2.rectangle(img,(0-400+x,100),(0+x,200),(255,255,255),-1)
    cloud=cv2.circle(img,(0-200+x,100),100,(255,255,255),-1)
def grass():
    g=cv2.rectangle(img,(0,600),(900,500),(150,255,100),-1)
def tree(x):
    t=cv2.rectangle(img,(600-x,670),(620-x,550),(50,100,150),-1)
    t=cv2.rectangle(img,(570-x,550),(650-x,500),(50,255,150),-1)
def trees():
    for i in range (5):
        tree(i*100)
def flower(x):
    f=cv2.rectangle(img,(850-x,670),(860-x,570),(50,255,0),-1)
    f=cv2.circle(img,(855-x,570),15,(255,255,255),-1)
    f=cv2.circle(img,(855-x,570),10,(50,150,255),-1)
def flowers():
    for i in range (5):
        flower(i*50)
def street():
    st=cv2.line(img,(0,300),(900,300),(255,255,255),10)
    st=cv2.line(img,(0,500),(900,500),(255,255,255),10)
    st=cv2.line(img,(800,300),(800,500),(255,255,255),30)
class Factory:
    def led_factory(x=100,y=430,a=0):
        l=cv2.circle(img,(x+93+a,y+10),5,(220,190,190),-1)
        l=cv2.circle(img,(x+110+a,y+10),5,(220,190,190),-1)
        l=cv2.circle(img,(x+120+a,y+10),10,(220,190,190),-1)
        l=cv2.circle(img,(x+130+a,y+10),15,(220,190,190),-1)
        l=cv2.circle(img,(x+140+a,y+10),20,(220,190,190),-1)
        l=cv2.circle(img,(x+150+a,y+10),25,(220,190,190),-1)
        l=cv2.circle(img,(x+160+a,y+10),30,(220,190,190),-1)
        l=cv2.circle(img,(x+170+a,y+10),35,(220,190,190),-1)
        l=cv2.circle(img,(x+180+a,y+10),40,(220,190,190),-1)
        l=cv2.circle(img,(x+190+a,y+10),45,(220,190,190),-1)
        l=cv2.circle(img,(x+200+a,y+10),50,(220,190,190),-1)
    def car_factory(a=0,x=100,xx=100,y=430,blue=0,green=0,red=0,bs=20):
        sh=cv2.rectangle(img,(x+a,y),(x+100+a,y+40),(blue,green,red),-1)
        sh=cv2.rectangle(img,(xx+20+a,y-30),(xx+80+a,y),(blue,green,red),-1)
        b=cv2.circle(img,(x+20+a,y+40),bs,(0,255,0),-1)
        b=cv2.circle(img,(x+80+a,y+40),bs,(0,255,0),-1)
    def __init__(self,a=0,x=100,y=430,blue=0,green=0,red=0,bs=20,led=0,c=4):
        if c==4:
            Factory.car_factory(a,x,100,y,blue,green,red,bs)    
        if c==2:
            Factory.car_factory(a,x,110,y,blue,green,red,bs)
        if  led==1:
            Factory.led_factory(x,y,a)
    def Toman(led=0,c=2):
        toman=0
        if  led==1:
            toman=toman+5000000
        if c==2:
            toman=toman+500000000
        if c==4:
            toman=toman+1000000000
        print(f'toman:{toman}')
    def car_show(self):
        cv2.imshow("Image", img)
        cv2.waitKey(10)
        video.write(img)
def earth():
    street()
    sky()
    grass()
    sun()
    trees()
    flowers()
format=cv2.VideoWriter_fourcc(*'mp4v')
video=cv2.VideoWriter('output/مسابقه.mp4',format,24.0,(900,600))
earth()
car=Factory(0,100,330,0,0,255,20,1,4)
car=Factory(0,100,430,255,0,0,255,0,2)
car.car_show()
clouds=0
i=0
p=0
while True:
    earth_reset()
    img = np.zeros((600, 900, 3), np.uint8)
    earth()
    car=Factory(i,100,330,0,0,255,20,1,4)
    car=Factory(p,100,430,255,0,0,25,0,2)
    cloud(clouds)
    car.car_show()
    i=i+1
    k=cv2.waitKey(30) & 0xff
    if k==ord('q'):
        p=p+2
        car=Factory(p,100,430,255,0,0,25,0,2)
        car.car_show()
    if p==700:
        o2=cv2.putText(img,'Victory',(300,100),cv2.FONT_HERSHEY_SIMPLEX,3,(0,255,0),2,cv2.LINE_AA)
        car.car_show()
        time.sleep(5)
        break
    if i==700:
        o=cv2.putText(img,'failed',(300,100),cv2.FONT_HERSHEY_SIMPLEX,3,(0,0,255),2,cv2.LINE_AA)
        car.car_show()
        time.sleep(5)
        break
    if p==700 and i==700:
        o2=cv2.putText(img,'Equal',(300,100),cv2.FONT_HERSHEY_SIMPLEX,3,(200,50,200),2,cv2.LINE_AA)
        car.car_show()
        time.sleep(5)
        break
    clouds=clouds+5
    if clouds>=1500:
        clouds=0
