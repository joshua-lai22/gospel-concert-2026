#!/usr/bin/env python3
"""產生 songs/o-holy-night.json（《聖善夜》O Holy Night，獨唱＋女低音一、二＋男高音）。
音符寫法見 README。這首另外用到：
  (X)/時值      只有反覆第二次才唱（第一次休息）
  (X|Y)/時值    第二次唱 X，第一次唱 Y
男高音原譜是高音譜表低八度記譜，這裡寫的是實際音高。"""
import json, pathlib
from fractions import Fraction as F
S={};A1={};A2={};T={}
R='r/2.'
def M(n,s,a1=R,a2=None,t=R):
    S[n]=s;A1[n]=a1;A2[n]=a1 if a2 is None else a2;T[n]=t
# ---- 主歌（獨唱）----
M(1,'C#4/4.:喔 C#4/4:聖 C#4/8:善'); M(2,'E4/4.~:夜 E4/4 E4/8:群'); M(3,'F#4/4:星 F#4/8:閃 D4/4:爍 F#4/8:多'); M(4,'A4/2.:光'); M(5,'E4/4:明 E4/8:在 C#4/4:伯 B3/8:利')
M(6,'A3/4.:恒 C#4/4:救 D4/8:主'); M(7,'E4/4.:今 D4/4:夜 B3/8:降'); M(8,'A3/2.~:生'); M(9,'A3/4. r/4.'); M(10,'C#4/4.:迷 C#4/4:茫 C#4/8:大'); M(11,'E4/4.~:地 E4/4 E4/8:罪')
M(12,'F#4/4:惡 F#4/8:虛 D4/4:空 F#4/8:中'); M(13,'A4/2.:嘆'); M(14,'E4/4:息 E4/8:直 D#4/4:到 C#4/8:晨'); M(15,'G#4/4.:曦 E4/4:顯 F#4/8:現'); M(16,'G#4/4.:帶 A4/4:來 G#4/8:黎')
M(17,'C#4/2.~:明'); M(18,'C#4/4. r/4 E4/8:有')
# ---- 導歌 ----
M(19,'E4/4.:真 F#4/4.:光','E4/2.~:Ooh','B3/2.~:Ooh','G#3/2.~:Ooh')
M(20,'B3/4.:顯 E4/4.:現','E4/2.','B3/2.','G#3/2.')
M(21,'F#4/4:恩 E4/8:典 A4/4:照 C#4/8:亮','D4/2.','B3/2.','F#3/2.')
M(22,'F#4/4.:世 E4/4:人 E4/8:齊','C#4/4. r/4.','A3/4. r/4.','E3/4. r/4.')
M(23,'E4/4.:揮 F#4/4.:別','E4/2.~:Ooh','B3/2.~:Ooh','G#3/2.~:Ooh')
M(24,'B3/4.:長 E4/4:夜 E4/8:迎','E4/2.','B3/2.','G#3/2.')
M(25,'F#4/4:接 E4/8:榮 A4/4:耀 C#4/8:早','D4/2.','B3/2.','F#3/2.')
M(26,'E4/4.:晨 r/4.','C#4/4. r/4.','A3/4. r/4.','E3/4. r/4.')
# ---- 副歌（第 27–50 小節反覆一次）----
M(27,'A4/2.~:俯','r/4. F#4/4.~:俯',None,'r/4. C#4/4.~:俯')
M(28,'A4/4. G#4/4:伏 F#4/8:敬','F#4/4. E4/4:伏 C#4/8:敬',None,'C#4/4. B3/4:伏 A3/8:敬')
M(29,'G#4/2.~:拜','E4/2.~:拜','B3/2.~:拜','G#3/2.~:拜')
M(30,'G#4/4. r/4 G#4/8:讓','E4/4. r/4.','B3/4. r/4.','G#3/4. r/4.')
M(31,'B4/2.~:讚','r/4. F#4/4.~:讚',None,R)
M(32,'B4/4 F#4/8:美 F#4/4:聲 F#4/8:傳','F#4/4 F#4/8:美 F#4/4:聲 F#4/8:傳','F#4/4 F#4/8:美 F#4/4:聲 E4/8:傳','D4/4:讚 C#4/8:美 C#4/4:聲 B3/8:傳')
M(33,'A4/2.:萬','F#4/2.:萬',None,'C#4/2.:萬')
M(34,'A4/4.:邦 r/4 A4/8:喔','F#4/4.:邦 r/4 G#4/8',None,'C#4/4.:邦 r/4.')
M(35,'C#5/2.:聖','A4/2.:聖',None,'E4/4.~:聖 E4/4 F#4/8')
M(36,'B4/4. r/4 E4/8:善','G#4/2.',None,'E4/2.')
M(37,'A4/2.~:夜','B4/2.:Ah','F#4/2.:Ah','D4/2.:Ah')
M(38,'A4/4. G#4/4:救 F#4/8','A4/4. r/4.','E4/4. r/4.','C#4/4. r/4.')
M(39,'E4/2.~:主','r/4. (G#4)/4:救 (F#4)/8',None,R)
M(40,'E4/4 E4/8:基 F#4/4:督 E4/8:降','(E4)/4:主 E4/8:基 (B4|F#4)/4:督 (A4|E4)/8:降','(E4)/4:主 E4/8:基 F#4/4:督 E4/8:降','r/4 E4/8:基 F#4/4:督 E4/8:降')
M(41,'E4/2.:生','(A4|E4)/2.:生','E4/2.:生','E4/2.:生')
M(42,'r/4. A4/4.:喔','r/4. A4/4.:喔',None,'r/4. C#4/4.:喔')
M(43,'B4/2.:聖','G#4/2.:聖',None,'E4/2.:聖')
M(44,'r/4. E4/4.:善','r/4. E4/4.:善',None,'r/4. A3/4.:善')
M(45,'E5/2.:夜','C#5/2.:夜','A4/2.~:夜','A4/2.:夜')
M(46,'D5/4. C#5/4:救 B4/8','B4/4. A4/4:救 F#4/8','A4/4. A4/4:救 B4/8','F#4/4. E4/4:救 D4/8')
M(47,'A4/2.:主','E4/2.:主','A4/2.:主','C#4/2.:主')
M(48,'G#4/4.:基 A4/4:督 B4/8:降','D4/4.:基 D4/4:督 E4/8:降','E4/4.:基 E4/4:督 F#4/8:降','B3/4.:基 C#4/4:督 D4/8:降')
M(49,'A4/2.~:生','C#4/2.~:生','E4/2.~:生','C#4/2.~:生')
M(50,'A4/2.','C#4/2.','E4/2.','C#4/2.')

DUR={'1':F(4),'2':F(2),'4':F(1),'8':F(1,2),'16':F(1,4)}
def mlen(m):
    t=F(0)
    for tok in m.split():
        d=tok.split(':')[0].rsplit('/',1)[1].rstrip('~'); trip=d.endswith('t'); d=d.rstrip('t'); dot=d.endswith('.'); d=d.rstrip('.')
        t+=DUR[d]*(F(3,2) if dot else 1)*(F(2,3) if trip else 1)
    return t
for n in range(1,51):
    for k,x in zip(('S','A1','A2','T'),(S,A1,A2,T)): assert mlen(x[n])==3,(n,k,mlen(x[n]))
lst=lambda x:[x[n] for n in range(1,51)]
solo=[{"clef":"treble","parts":["S"]}]
three=[{"clef":"treble","parts":["S"]},{"clef":"treble","parts":["A1","A2"]},{"clef":"treble8","parts":["T"]}]
four=[{"clef":"treble","parts":["S"]},{"clef":"treble","parts":["A1"]},{"clef":"treble","parts":["A2"]},{"clef":"treble8","parts":["T"]}]
song={
 "id":"o-holy-night","title":"聖善夜","subtitle":"O Holy Night",
 "credits":"詞：Placide Cappeau｜曲：Adolphe Adam｜英譯：John S. Dwight｜中文譯詞：林婉容｜和聲編曲：吳瑋庭 Tina Wu",
 "key":"A","mode":"major","time":[6,8],"tempo":52,"tempoText":"譜上未標速度",
 "sections":[{"name":"主歌","from":1,"to":18},{"name":"導歌","from":19,"to":26},{"name":"副歌","from":27,"to":50}],
 "repeats":[{"from":27,"to":50}],
 "staffSets":{"solo":solo,"three":three,"four":four},
 "layout":{"systems":[[1,5,"solo"],[6,11,"solo"],[12,16,"solo"],[17,21,"three"],[22,26,"three"],[27,32,"three"],[33,38,"three"],[39,44,"three"],[45,50,"four"]],"pages":[4,3,2],"firstPage":1},
 "parts":[
  {"id":"S","name":"女高音","short":"S","voice":"female","measures":lst(S)},
  {"id":"A1","name":"女低音一","short":"A1","voice":"female","measures":lst(A1)},
  {"id":"A2","name":"女低音二","short":"A2","voice":"female","measures":lst(A2)},
  {"id":"T","name":"男高音","short":"T","voice":"male","measures":lst(T)}],
 "notes":"第 27–50 小節反覆一次；第 39–41 小節女低音上方的音第二次才唱。原譜第 17–44 小節女低音一、二寫在同一行。"
}
p=pathlib.Path(__file__).resolve().parent.parent/'songs'/'o-holy-night.json'
p.write_text(json.dumps(song,ensure_ascii=False,indent=1),encoding='utf-8'); print('ok',p.stat().st_size)
