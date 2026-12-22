from run3 import *
os.chdir(ROOT)
with sync_playwright() as pw:
    b,pg=open_page(pw,'sheet.html'); im=grab(pg,0); b.close()
page=np.full((2000,1602,3),(230,246,255),np.uint8); page[200:]=im
def txt(s,size,x,y,f=GAE,c=(40,52,78)):
    m,px,py,cc=text_layer(s,f,size,c,x,y); h,w=m.shape; a=(m/255.)[...,None]
    page[py:py+h,px:px+w]=(page[py:py+h,px:px+w]*(1-a)+np.array(c)*a).astype(np.uint8)
txt('콩톡몽 캐릭터 시트',96,800,80)
txt('정면 · 반측면 · 측면  /  뒷면 · 웃음 · 인사',48,800,165,PEN)
for i,n in enumerate(['씨앗 콩이','물방울 톡이','구름 몽이']): txt(n,48,120,228+i*600)
cv2.imwrite('out/콩톡몽 캐릭터 시트.png',page)
