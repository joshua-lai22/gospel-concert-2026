#!/usr/bin/env python3
"""產生 songs/zhu-sui-ran.json（《主雖然》四部合唱）。
每小節一個字串；音符寫法： 音名八度/時值[:歌詞]
  時值 1=全音符 2=二分 4=四分 8=八分 16=十六分，加 . 為附點，加 t 為三連音
  r/4 為休止符；音符後加 ~ 表示與下一個同音連結（tie）
"""
import json, re, pathlib
from fractions import Fraction as F

def lyr(m, words):
    """把歌詞依序掛到非休止、非連結延續的音符上"""
    out=[]; i=0; tied=False
    for tok in m.split():
        if tok.startswith('r/'): out.append(tok); continue
        if tied: out.append(tok)
        else:
            out.append(tok+(':'+words[i] if i<len(words) and words[i] else '')); i+=1
        tied=tok.endswith('~')
    assert i==len(words), (m,words,i)
    return ' '.join(out)

S={};A={};T={};B={};W={}
def M(n,s,a,t,b,w): S[n],A[n],T[n],B[n],W[n]=s,a,t,b,list(w)

M(0,'F4/8 Gb4/8','Db4/8 Db4/8','Ab3/8 Ab3/8','Db3/8 Eb3/8','主雖')
M(1,'Ab4/4. Db4/8 Db5/8 Db5/8 Bb4/8 Gb4/8','Db4/4. Db4/8 Db4/8 Db4/8 Gb4/8 Db4/8',
    'Ab3/4. Ab3/8 Bb3/8 Bb3/8 Db4/8 Bb3/8','F3/4. F3/8 Gb3/8 Gb3/8 Gb3/8 Gb3/8','然以艱難給你')
M(2,'Bb4/4 Ab4/2 F4/4','Gb4/4 F4/2 Db4/4','Db4/4 Db4/2 Ab3/4','Db3/4 Db3/2 Db3/4','當餅祂')
M(3,'Bb4/8 Ab4/8 r/8 F4/8 Bb4/8 Ab4/8 F4/8 Db4/8','Db4/8 Db4/8 r/8 Db4/8 Db4/8 Db4/8 Db4/8 Bb3/8',
    'Gb3/8 F3/8 r/8 F3/8 F3/8 F3/8 G3/8 G3/8','Db3/8 Db3/8 r/8 Db3/8 Bb2/8 Bb2/8 Eb3/8 Eb3/8','雖然以困苦給你')
M(4,'F4/4 Eb4/2 F4/8 Gb4/8','Db4/4 C4/2 C4/8 C4/8','Ab3/4 Gb3/2 Ab3/8 Ab3/8','Ab2/4 Ab2/2 Ab3/8 Gb3/8','當水你的')
M(5,'Ab4/4 Ab4/8 Ab4/8 Ab4/4 F4/4','Eb4/4 Db4/8 C4/8 Db4/4 F4/4','Ab3/4 Ab3/8 Gb3/8 F3/4 Ab3/4','F3/4 F3/8 Eb3/8 Db3/4 Db3/4','教師卻不再')
M(6,'Db5/4 Bb4/2 C5/8 Db5/8','Gb4/2 E4/4 E4/8 E4/8','Bb3/4 Db4/2 C4/8 Bb3/8','Gb3/2 G3/4 G3/8 G3/8','隱藏你的')
M(7,'Ab4/4 F4/8 Gb4/8 Ab4/4 Eb4/8 Eb4/8','F4/4 Db4/8 Db4/8 Db4/4 Bb3/8 C4/8',
    'Db4/4 Ab3/8 Ab3/8 Gb3/4 Gb3/8 Gb3/8','Ab3/4 Ab2/8 Ab2/8 Ab2/4 Ab2/8 Ab2/8','眼必看見你的')
M(8,'Db4/2. Db5/8t Db5/8t Db5/8t','Db4/2. Db5/8t Db5/8t Db5/8t','F3/2. Db4/8t Db4/8t Db4/8t','Db3/2. Db4/8t Db4/8t Db4/8t','主你或向')
M(9,'Db5/4. Db5/8 Eb5/8 Db5/8 Gb4/8 Bb4/8','Bb4/4. Bb4/8 Gb4/8 Gb4/8 Db4/8 Gb4/8',
    'Db4/4. Db4/8 Bb3/8 Bb3/8 Bb3/8 Db4/8','Gb3/4. Gb3/8 Gb3/8 Gb3/8 Gb3/8 Gb3/8','左或向右你必')
M(10,'Bb4/4 Ab4/2 F4/4','E4/4 F4/2 Db4/4','Db4/4 Db4/2 Ab3/4','G3/4 Bb3/2 Ab3/4','聽見或')
M(11,'Bb4/8 Ab4/8 r/8 F4/8 Bb4/8 Ab4/8 Db4/8 F4/8','Db4/8 Db4/8 r/8 Db4/8 Db4/8 Db4/8 Bb3/8 Db4/8',
    'Gb3/8 F3/8 r/8 Db3/8 F3/8 F3/8 G3/8 G3/8','Gb3/8 F3/8 r/8 Db3/8 Bb2/8 Bb2/8 Eb3/8 Eb3/8','向左或向右你必')
M(12,'F4/4 Eb4/4 r/8 F4/8 F4/8 Gb4/8','C4/4 C4/4 r/8 C4/8 C4/8 C4/8','Ab3/4 Gb3/4 r/8 Ab3/8 Ab3/8 Ab3/8','Ab2/4 Ab2/4 r/8 Ab3/8 Ab3/8 Gb3/8','聽見後面有')
M(13,'Ab4/8 Db5/8 Db5/4 Eb5/4 Db5/4','Eb4/8 Db4/8 Db4/8 Eb4/8 F4/4 A4/4','Ab3/8 Ab3/8 Ab3/4 A3/4 Db4/4','F3/8 F3/8 F3/4 F3/4 F3/4','聲音說這是')
M(14,'Db5/4 Bb4/2 C5/8 Db5/8','Bb4/4 Gb4/8 F4/8 E4/4 E4/8 E4/8','Db4/4 Db4/2 C4/8 Bb3/8','Gb3/4 Gb3/4 G3/4 G3/8 G3/8','正路你要')
M(15,'Ab4/8 F4/4. Eb4/4 Eb4/4','F4/8 Db4/4. Bb3/4 C4/4','Db4/8 Ab3/4. Gb3/4 Gb3/4','Ab3/8 Ab3/4. Ab2/4 Ab2/4','行走在其')
M(16,'Db4/2. F4/8 Gb4/8','Db4/2. r/4','F3/2. r/4','Db3/2. r/4','間主雖')
# ---- 第二段：獨唱（或齊唱）＋ Oo 伴唱 ----
M(17,S[1],'F4/8 Eb4/8 Db4/2.','Db4/8 Ab3/8 F3/8 Ab3/8 Bb3/2','Db4/8 Ab3/8 F3/8 Ab3/8 Gb3/2',W[1])
M(18,S[2],'Gb4/4 F4/2.','Db4/1~','Db3/2 F3/4 Ab3/4',W[2])
M(19,S[3],'Db4/2. G4/4','Db4/1~','Db4/4 C4/4 Bb3/4 F3/4',W[3])
M(20,S[4],'Gb4/2~ Gb4/4. r/8','Db4/2 C4/4. r/8','Eb3/4 Bb3/4 Ab3/4. r/8',W[4])
M(21,'Ab4/4 Ab4/8 Ab4/8 Ab4/4 Db5/4','F4/1','Eb4/4 Db4/4 Eb4/4 Db4/4','Eb4/4 Db4/4 Cb4/2',W[5])
M(22,S[6],'Ab4/8 Gb4/8 F4/8 Eb4/8 Db4/2~','Eb4/8 Db4/4 Bb3/8 Bb3/4 G3/4','Bb3/4 Gb3/4 Eb3/4 E3/4',W[6])
M(23,S[7],'Db4/2. Bb3/8 C4/8','Ab3/2 Gb3/2','F3/4 Bb2/4 Eb3/4 Ab2/4',W[7])
M(24,S[8],A[8],'F3/4 Gb3/4 Ab3/4 Db4/8t Db4/8t Db4/8t','Db3/4 Eb3/4 F3/4 Db4/8t Db4/8t Db4/8t',W[8])
# ---- 第三段 ----
M(25,S[9],A[9],T[9],B[9],W[9]); M(26,S[10],A[10],T[10],B[10],W[10]); M(27,S[11],A[11],T[11],B[11],W[11])
M(28,'F4/4 Eb4/4. F4/8 F4/8 Gb4/8','C4/4 C4/4. C4/8 C4/8 C4/8','Ab3/4 Gb3/4. Ab3/8 Ab3/8 Ab3/8','Ab2/4 Ab2/4. Ab3/8 Ab3/8 Gb3/8',W[12])
M(29,S[13],A[13],T[13],B[13],W[13]); M(30,S[14],A[14],T[14],B[14],W[14]); M(31,S[15],A[15],T[15],B[15],W[15])
M(32,S[8],A[8],T[8],B[8],'間你或向')
# ---- 第四段（結尾）----
M(33,S[9],A[9],T[9],B[9],W[9]); M(34,S[10],A[10],T[10],B[10],W[10]); M(35,S[11],A[11],T[11],B[11],W[11])
M(36,S[28],A[28],T[28],B[28],W[12])
M(37,'Ab4/8 Db5/8 Db5/8 r/8 Eb5/4 Db5/4','Eb4/8 Db4/8 Db4/8 r/8 F4/4 A4/4','Ab3/8 Ab3/8 Ab3/8 r/8 A3/4 Db4/4','F3/8 F3/8 F3/8 r/8 F3/4 F3/4','聲音說這是')
M(38,S[14],A[14],T[14],'Gb3/2 G3/4 G3/8 G3/8','正路你要')
M(39,'Ab4/4 F4/2.','F4/4 Db4/2.','Db4/4 Ab3/2.','Ab3/4 Ab3/2.','行走')
M(40,'Eb4/2 Eb4/2','Bb3/2 C4/2','Gb3/2 Gb3/2','Ab2/2 Ab2/2','在其')
M(41,'Db4/2.','Db4/2.','F3/2.','Db3/2.','間')

N=42
def count(m):
    c=0; tied=False
    for tok in m.split():
        if tok.startswith('r/'): continue
        if not tied: c+=1
        tied=tok.endswith('~')
    return c
OO=range(17,24)   # 這幾小節 A/T/B 唱 Oo
def part(src,name):
    out=[]
    tie_open=False
    for n in range(N):
        m=src[n]; w=W[n]
        if name=='S': out.append(lyr(m,w)); continue
        if n in OO:
            # 第 17 小節第一個音標 Oo，其餘不標
            out.append(lyr(m,['Oo']+['']*(count(m)-1)) if n==17 else m); continue
        if n==16: out.append(lyr(m,['間'])); continue
        if n==24 and name in 'TB': out.append(lyr(m,['','','','你','或','向'])); continue
        c=count(m)
        if c==len(w): out.append(lyr(m,w))
        elif name=='A' and n==6: out.append(lyr(m,list('隱藏你的')))
        elif name=='B' and n==6: out.append(lyr(m,list('隱藏你的')))
        elif name=='A' and n in (13,29): out.append(lyr(m,['聲','音','說','','這','是']))
        elif name=='A' and n in (14,30,38): out.append(lyr(m,['正','路','','','你','要']))
        elif name=='B' and n in (14,30): out.append(lyr(m,['正','路','','你','要']))
        else: raise SystemExit(f'歌詞數不合 {name} m{n}: {c} vs {len(w)}')
    return out

DUR={'1':F(4),'2':F(2),'4':F(1),'8':F(1,2),'16':F(1,4)}
def mlen(m):
    t=F(0)
    for tok in m.split():
        d=tok.split('/')[1].split(':')[0].rstrip('~')
        trip=d.endswith('t'); d=d.rstrip('t'); dot=d.endswith('.'); d=d.rstrip('.')
        v=DUR[d]
        if dot: v*=F(3,2)
        if trip: v*=F(2,3)
        t+=v
    return t
for n in range(N):
    ls={k:mlen(x[n]) for k,x in zip('SATB',(S,A,T,B))}
    exp = 1 if n==0 else 3 if n==41 else 4
    assert all(v==exp for v in ls.values()), (n,ls)

song={
 "id":"zhu-sui-ran","title":"主雖然","subtitle":"His Small Voice",
 "credits":"詞：王麗玲 節錄自聖經（以賽亞書 30:20–21）｜曲：王麗玲｜合唱編曲：周愛德",
 "key":"Db","mode":"major","time":[4,4],"tempo":72,"tempoText":"Andante，富感情、安慰地（無伴奏）",
 "pickupBeats":1,
 "sections":[
   {"name":"第一段 合唱","from":1,"to":16},
   {"name":"第二段 獨唱＋Oo","from":17,"to":24},
   {"name":"第三段 合唱","from":25,"to":32},
   {"name":"第四段 結尾","from":33,"to":41}],
 "staves":[{"clef":"treble","parts":["S","A"]},{"clef":"bass","parts":["T","B"],"lyrics":False}],
 "layout":{"systems":[[0,4],[5,8],[9,12],[13,[16,3]],[[16,3],20],[21,24],[25,28],[29,32],[33,36],[37,41]],"pages":[5,5],"firstPage":28},
 "fermatas":[
   {"measure":16,"beat":0,"beats":3,"stretch":1.5},
   {"measure":37,"beat":1.5,"beats":0.5,"stretch":2.5},
   {"measure":38,"beat":2,"beats":1,"stretch":2.0},
   {"measure":41,"beat":0,"beats":3,"stretch":1.8}],
 "parts":[
   {"id":"S","name":"女高音","short":"S","voice":"female","measures":part(S,'S')},
   {"id":"A","name":"女低音","short":"A","voice":"female","measures":part(A,'A')},
   {"id":"T","name":"男高音","short":"T","voice":"male","measures":part(T,'T')},
   {"id":"B","name":"男低音","short":"B","voice":"male","measures":part(B,'B')}],
 "notes":"第二段（第 17–24 小節）女高音為獨唱或齊唱旋律，其餘三部以 Oo 伴唱。"
}
# 緊湊但可讀的輸出：每小節一行
def dump(o):
    s=json.dumps(o,ensure_ascii=False,indent=1)
    return s
p=pathlib.Path(__file__).resolve().parent.parent/'songs'/'zhu-sui-ran.json'
p.write_text(dump(song),encoding='utf-8')
print('ok',p,p.stat().st_size)
