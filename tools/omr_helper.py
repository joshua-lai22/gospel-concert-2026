#!/usr/bin/env python3
"""掃描譜轉寫輔助：把 PDF 每一行譜放大，並標出每個符頭在五線譜上的位置（音名不含升降）。
用法： python3 tools/omr_helper.py 歌譜.pdf 輸出資料夾
需要： pdftoppm（poppler）、opencv-python、numpy
輸出的圖只用來協助人工（或 Claude）判讀，節奏與升降記號仍需看譜確認。
假設每一行是「高音譜表＋低音譜表」兩行一組。"""
import cv2, numpy as np, subprocess, sys, pathlib, glob
pdf,out=sys.argv[1],pathlib.Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
subprocess.run(['pdftoppm','-r','300','-gray','-png',pdf,str(out/'page')],check=True)
NAMES='CDEFGAB'
def name(step,clef):
    d=(30 if clef=='G' else 18)+step; return NAMES[d%7]+str(d//7)
for f in sorted(glob.glob(str(out/'page-*.png'))):
    im=cv2.imread(f,0); bw=(im<150).astype(np.uint8)*255; H,W=bw.shape
    rows=(bw>0).sum(axis=1); cand=[y for y in range(H) if rows[y]>W*0.40]
    groups=[]
    for y in cand:
        if groups and y-groups[-1][-1]<=2: groups[-1].append(y)
        else: groups.append([y])
    ys=[float(np.mean(g)) for g in groups]; staves=[]; i=0
    while i+4<len(ys):
        d=np.diff(ys[i:i+5])
        if np.all(np.abs(d-d.mean())<3) and 10<d.mean()<30: staves.append(ys[i:i+5]); i+=5
        else: i+=1
    sp=np.mean([(s[4]-s[0])/4 for s in staves]); k=int(round(sp*0.85))|1
    op=cv2.morphologyEx(bw,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,int(round(sp*0.63))|1)))
    n,lab,st,cen=cv2.connectedComponentsWithStats(op); col=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR)
    for si,s in enumerate(staves):
        clef='G' if si%2==0 else 'F'
        for i in range(1,n):
            x,y,w,h,a=st[i]
            if w<sp*0.7 or h<sp*0.5 or w>sp*2.3: continue
            parts=max(1,round(h/sp))
            for j in range(parts):
                cy=y+h*(j+0.5)/parts; cx=cen[i][0]
                if s[0]-4.2*sp<=cy<=s[4]+3.7*sp:
                    nm=name(round((s[4]-cy)/(sp/2)),clef)
                    cv2.circle(col,(int(cx),int(cy)),4,(0,0,255),-1)
                    cv2.putText(col,nm,(int(cx)+14,int(cy)+6),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),2)
    stem=pathlib.Path(f).stem
    for si in range(0,len(staves)-1,2):
        crop=col[max(0,int(staves[si][0]-5*sp)):int(staves[si+1][4]+5*sp)]; Wc=crop.shape[1]
        for kx in range(3):
            a=max(0,kx*Wc//3-40); b=min(Wc,(kx+1)*Wc//3+40)
            cv2.imwrite(str(out/f'{stem}-sys{si//2+1}{"abc"[kx]}.png'),cv2.resize(crop[:,a:b],None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC))
    print(f,'五線譜行數',len(staves))
