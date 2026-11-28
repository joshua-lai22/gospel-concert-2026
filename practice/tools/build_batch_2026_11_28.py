#!/usr/bin/env python3
"""產生五首歌的資料檔：普世歡騰、一同齊聲宣揚、齊來崇拜歌、最好的美事、We Wish You a Merry Christmas。
歌詞寫法：多段歌詞用 | 分開（第一段|第二段|…），歌詞裡的空白用 _ 。"""
import json, pathlib
from fractions import Fraction as F
OUT=pathlib.Path(__file__).resolve().parent.parent/'songs'
DUR={'1':F(4),'2':F(2),'4':F(1),'8':F(1,2),'16':F(1,4)}
def mlen(m):
    t=F(0)
    for tok in m.split():
        d=tok.split(':')[0].rsplit('/',1)[1].rstrip('~'); trip=d.endswith('t'); d=d.rstrip('t'); dot=d.endswith('.'); d=d.rstrip('.')
        t+=DUR[d]*(F(3,2) if dot else 1)*(F(2,3) if trip else 1)
    return t
def V(m,*verses):
    """把各段歌詞依序掛到唱的音上（休止與連結線延續的音不算）；'-' 表示這個音沒有字"""
    vs=[v.split() if isinstance(v,str) else list(v) for v in verses]; out=[]; i=0; tied=False
    for tok in m.split():
        if tok.startswith('r/'): out.append(tok); continue
        if tied: out.append(tok)
        else:
            ly=[(v[i] if i<len(v) and v[i]!='-' else '') for v in vs]
            while ly and ly[-1]=='': ly.pop()
            out.append(tok+(':'+'|'.join(ly) if ly else '')); i+=1
        tied=tok.endswith('~')
    for v in vs: assert len(v)==i,(m,v,i)
    return ' '.join(out)
def check(name,parts,lens):
    n=len(parts[0])
    for p in parts:
        assert len(p)==n,(name,len(p),n)
        for k,m in enumerate(p):
            exp=lens(k); assert mlen(m)==exp,(name,k,m,mlen(m),exp)
def save(song):
    p=OUT/(song['id']+'.json'); p.write_text(json.dumps(song,ensure_ascii=False,indent=1),encoding='utf-8'); print('ok',song['id'],p.stat().st_size)
SATB=lambda S,A,T,B:[{"id":"S","name":"女高音","short":"S","voice":"female","measures":S},{"id":"A","name":"女低音","short":"A","voice":"female","measures":A},{"id":"T","name":"男高音","short":"T","voice":"male","measures":T},{"id":"B","name":"男低音","short":"B","voice":"male","measures":B}]
STAVES2=[{"clef":"treble","parts":["S","A"]},{"clef":"bass","parts":["T","B"],"lyrics":False}]

# ================= 普世歡騰 Joy to the World（D 大調 2/4，四部）=================
S=[V('D5/4 C#5/8. B4/16','普 世 歡','普 世 歡','罪 惡 憂','主 藉 真'),V('A4/4. G4/8','騰 救','騰 主','愁 不','理 恩'),V('F#4/4 E4/4','主 下','治 萬','容 再','治 萬'),
   V('D4/4. A4/8','降 大','方 民','長 世','方 要'),V('B4/4. B4/8','地 接','眾 首','途 荊','使 萬'),V('C#5/4. C#5/8','她 君','當 歌','棘 消','邦 證'),
   V('D5/4. D5/8','王 惟','唱 沃','亡 化','明 上'),V('D5/8 C#5/8 B4/8 A4/8','願 - 眾 -','野 - 洪 -','詛 - 為 -','主 - 公 -'),
   V('A4/8. G4/16 F#4/8 D5/8','心 - - 預','濤 - - 山','恩 - - 無','義 - - 無'),V('D5/8 C#5/8 B4/8 A4/8','備 - 地 -','石 - 平 -','遠 - 弗 -','限 - 榮 -'),
   V('A4/8. G4/16 F#4/8 F#4/8','方 - - 諸','原 - - 響','屆 - - 到','光 - - 主'),V('F#4/8 F#4/8 F#4/8 F#4/16 G4/16','天 萬 物 歌 -','應 歌 聲 嘹 -','處 主 澤 流 -','愛 奇 妙 莫 -'),
   V('A4/4. G4/16 F#4/16','唱 諸 -','亮 響 -','長 到 -','名 主 -'),V('E4/8 E4/8 E4/8 E4/16 F#4/16','天 萬 物 歌 -','應 歌 聲 嘹 -','處 主 澤 流 -','愛 奇 妙 莫 -'),
   V('G4/4. F#4/16 E4/16','唱 諸 -','亮 響 -','長 到 -','名 主 -'),V('D4/8 D5/4 B4/8','天 - 諸','應 - 響','處 - 到','愛 - 主'),
   V('A4/8. G4/16 F#4/8 G4/8','天 - - 萬','應 - - 歌','處 - - 主','愛 - - 奇'),V('F#4/4 E4/4','物 歌','聲 嘹','澤 流','妙 莫'),V('D4/2','唱','亮','長','名')]
A=['F#4/4 A4/8. G4/16','F#4/4. E4/8','D4/4 C#4/4','D4/4. D4/8','G4/4. G4/8','E4/4. E4/8','F#4/4. F#4/8','F#4/8 A4/8 G4/8 F#4/8','F#4/8. E4/16 D4/8 F#4/8','F#4/8 A4/8 G4/8 F#4/8',
   'F#4/8. E4/16 D4/8 D4/8','D4/8 D4/8 D4/8 D4/16 E4/16','F#4/4. E4/16 D4/16','C#4/8 C#4/8 C#4/8 C#4/16 D4/16','E4/4. D4/16 C#4/16','D4/8 F#4/4 G4/8','F#4/8. E4/16 D4/8 E4/8','D4/4 C#4/4','D4/2']
T=['D4/4 D4/8. D4/16','D4/4. B3/8','A3/4. G3/8','F#3/4. D4/8','D4/4. D4/8','A3/4. A3/8','A3/4. A3/8','A3/4 D4/4','D4/4. A3/8','A3/4 D4/4',
   'D4/4. r/8','r/4 r/8 A3/8','A3/8 A3/8 A3/8 A3/8','A3/2~','A3/4. A3/16 G3/16','F#3/8 A3/4 D4/8','D4/4. B3/8','A3/4 A3/8 G3/8','F#3/2']
B=['D3/4 D3/8. D3/16','D3/4. G2/8','A2/4 A2/4','D3/4. F#3/8','G3/4. G3/8','A3/4. A3/8','D3/4. D3/8','D3/4 D3/4','D3/4. D3/8','D3/4 D3/4',
   'D3/4. r/8','r/4 r/8 D3/8','D3/8 D3/8 D3/8 D3/8','A3/4. A2/8','A2/8 A2/8 A2/8 A2/8','D3/4. D3/8','D3/4. G2/8','A2/4 A2/4','D3/2']
check('joy',[S,A,T,B],lambda k:2)
save({"id":"joy-to-the-world","title":"普世歡騰","subtitle":"Joy to the World","credits":"詞：Isaac Watts, 1719｜傳統詩歌",
 "key":"D","mode":"major","time":[2,4],"tempo":104,"tempoText":"♩= 104",
 "staves":STAVES2,"layout":{"systems":[[1,[7,1.5]],[[7,1.5],[11,1.5]],[[11,1.5],[15,1.5]],[[15,1.5],19]],"pages":[4],"firstPage":1},
 "parts":SATB(S,A,T,B),"notes":"共四段歌詞，播放一次是一段，可用反覆練習重複。"})

# ================= 齊來崇拜歌 O Come, All Ye Faithful（G 大調 4/4，四部，弱起 1 拍）=================
S=[V('G4/4','齊','由','天'),V('G4/2 D4/4 G4/4','來 宗 主','上 主 的','使 結 成'),V('A4/2 D4/4 D4/4','信 徒 快','上 主 光','樂 隊 歡'),
   V('B4/4 A4/4 B4/4 C5/4','樂 - 又 歡','明 - 的 光','然 - 同 歌'),V('B4/2 A4/4 G4/4','欣 - 齊','明 - 虛','唱 - 光'),V('G4/2 F#4/4 E4/4','來 一 齊','心 並 不','明 眾 天'),
   V('F#4/4 G4/4 A4/4 B4/4','來 - 大 家','嫌 - 童 貞','軍 - 來 高'),V('F#4/2 E4/4. D4/8','上 伯 利','女 胎 中','聲 同 讚'),V('D4/2. D4/4','恆 來','生 真','揚 至'),
   V('D5/2 C5/4 B4/4','朝 見 聖','主 的 真','高 的 處'),V('C5/2 B4/4 B4/4','嬰 天 使','主 是 生','所 榮 耀'),V('A4/4 B4/4 G4/4 A4/4','王 - 已 降','成 - 非 造','歸 - 與 君'),
   V('F#4/4. E4/8 D4/4 G4/4','生 - - 齊','成 - - -','王 - - -'),V('G4/4 F#4/4 G4/4 A4/4','來 虔 誠 同'),V('G4/2 D4/4 B4/4','崇 拜 齊'),V('B4/4 A4/4 B4/4 C5/4','來 虔 誠 同'),
   V('B4/2 A4/4 B4/4','崇 拜 齊'),V('C5/4 B4/4 A4/4 G4/4','來 虔 誠 同'),V('F#4/2 G4/4 C5/4','崇 拜 -'),V('B4/2 A4/4. G4/8','主 - 基'),V('G4/2.','督')]
A=['D4/4','D4/2 D4/4 B3/4','D4/2 D4/4 D4/4','D4/2 D4/4 E4/4','D4/2. B3/4','B3/4 C#4/4 D4/4 C#4/4','D4/2 D4/4 D4/4','D4/2 C#4/4. D4/8','D4/2. D4/4',
   'D4/2 E4/8 F#4/8 G4/4','D4/4 F#4/4 G4/4 D4/4','D4/2 E4/4 E4/4','D4/2. D4/4','D4/4 D4/4 D4/4 D4/4','D4/2 D4/4 D4/4','D4/4 D4/4 D4/4 D4/4','D4/2 D4/4 G4/4',
   'E4/8 F#4/8 G4/4 D4/4 C#4/4','D4/2 D4/4 E4/4','D4/2 C4/4. B3/8','B3/2.']
T=['B3/4','B3/2 G3/4 G3/4','F#3/2 A3/4 F#3/4','G3/4 A3/4 G3/4 G3/4','G3/2 F#3/4 G3/4','G3/2 A3/4 A3/4','A3/4 G3/4 F#3/4 E3/4','A3/2 G3/4. F#3/8','F#3/2. D3/4',
   'D4/4 B3/4 C4/4 D4/4','C4/2 D4/4 G3/4','A3/4 G3/4 B3/4 C4/4','A3/4. G3/8 F#3/4 B3/4','B3/4 A3/4 B3/4 C4/4','B3/2 B3/4 G3/4','G3/4 F#3/4 G3/4 A3/4','G3/2 F#3/4 D4/4',
   'C4/4 D4/4 A3/4 A3/4','A3/2 G3/4 G3/4','G3/2 F#3/4. G3/8','G3/2.']
B=['G2/4','G2/2 B2/4 G2/4','D3/2 F#3/4 D3/4','G3/4 F#3/4 G3/4 C3/4','D3/2. E3/4','E3/2 D3/4 A2/4','D3/4 B2/4 F#2/4 G2/4','A2/2 A2/4. D3/8','D3/2. D3/4',
   'B3/2 A3/4 G3/4','A3/2 G3/4 G3/4','F#3/4 G3/4 E3/4 C3/4','D3/2. r/4','r/1','r/1','r/1','r/2 r/4 G3/4',
   'A3/4 G3/4 F#3/4 E3/4','D3/4 C3/4 B2/4 C3/4','D3/2 D3/4. G2/8','G2/2.']
check('adeste',[S,A,T,B],lambda k:1 if k==0 else 3 if k==20 else 4)
save({"id":"o-come-all-ye-faithful","title":"齊來崇拜歌","subtitle":"O Come, All Ye Faithful","credits":"詞曲：John F. Wade, 1743｜傳統詩歌",
 "key":"G","mode":"major","time":[4,4],"tempo":94,"tempoText":"♩= 94","pickupBeats":1,
 "sections":[{"name":"主歌","from":1,"to":12},{"name":"副歌","from":13,"to":20}],
 "staves":STAVES2,"layout":{"systems":[[0,[6,2]],[[6,2],[12,3]],[[12,3],[16,3]],[[16,3],20]],"pages":[4],"firstPage":1},
 "parts":SATB(S,A,T,B),"notes":"主歌三段歌詞，副歌相同；播放一次是一段。副歌前三句男低音休息。"})

# ================= We Wish You a Merry Christmas（G 大調 3/4，四部，弱起 1 拍，D.C. al Fine）=================
S=[V('D4/4','We','O','And_we',"It's_a"),
   V('G4/4 G4/8 A4/8 G4/8 F#4/8','wish you a mer- ry','bring us a fig- gy',"won't go un- til we've",'sea- son - for -'),
   V('E4/4 C4/4 E4/4','Christ- mas. We','pud- ding. O','got some. And_we',"mu- sic. It's_a"),
   V('A4/4 A4/8 B4/8 A4/8 G4/8','wish you a mer- ry','bring us a fig- gy',"won't go un- til we've",'sea- son - for -'),
   V('F#4/4 D4/4 D4/4','Christ- mas. We','pud- ding. O','got some. And_we',"mu- sic. It's_a"),
   V('B4/4 B4/8 C5/8 B4/8 A4/8','wish you a mer- ry','bring us a fig- gy',"won't go un- til we've",'sea- son - for -'),
   V('G4/4 E4/4 D4/8 D4/8','Christ- mas And a','pud- ding And -','got some So -','mu- sic And a'),
   V('E4/4 A4/4 F#4/4','hap- py New','bring it right','bring some out','time of good'),
   V('G4/2 D4/4','Year! Good','here. -','here. -','Cheer. -'),
   V('G4/4 G4/4 G4/4','tid- ings we'),V('F#4/2 F#4/4','bring to'),V('G4/4 F#4/4 E4/4','you and your'),V('D4/2 A4/4','kin. Good'),
   V('B4/4 A4/4 G4/4','tid- ings for'),V('D5/4 D4/4 D4/8 D4/8','Christ- mas and a'),V('E4/4 A4/4 F#4/4','hap- py New'),V('G4/2','Year!')]
A=['A3/4','D4/4 D4/8 D4/8 D4/8 D4/8','C4/4 G3/4 D4/4','E4/4 E4/8 E4/8 E4/8 E4/8','D4/4 A3/4 C4/4','F#4/4 F#4/8 F#4/8 F#4/8 F#4/8','E4/4 B3/4 B3/8 B3/8','C4/4 F#4/4 D4/8 C4/8','D4/2 C4/4',
   'D4/4 D4/4 D4/4','D4/2 D4/4','E4/4 D4/4 C#4/4','A3/2 F#4/4','G4/4 F#4/4 D4/4','F#4/4 A3/4 B3/8 B3/8','C4/4 F#4/4 C4/4','D4/2']
T=['F#3/4','B3/4 B3/8 C4/8 B3/8 B3/8','G3/4 E3/4 G#3/4','C#4/4 C#4/8 C#4/8 C#4/8 C#4/8','A3/4 F#3/4 A3/4','B3/4 B3/8 C4/8 B3/8 B3/8','B3/4 G3/4 D3/8 D3/8','G3/4 C4/4 A3/4','B3/2 A3/4',
   'B3/4 B3/4 B3/4','A3/2 A3/4','B3/4 A3/4 A3/4','F#3/2 C4/4','D4/4 D4/4 B3/4','A3/4 F#3/4 D3/8 D3/8','G3/4 C4/4 A3/4','B3/2']
B=['D3/4','G3/4 G3/8 G3/8 G3/8 G3/8','C3/4 C3/4 B2/4','G3/4 G3/8 G3/8 G3/8 A3/8','D3/4 D3/4 F#3/4','D#3/4 D#3/8 D#3/8 D#3/8 D#3/8','E3/4 E3/4 G2/8 G2/8','C3/4 D3/4 D3/4','G2/2 F#3/4',
   'G3/4 G3/4 G3/4','D3/2 D3/4','E3/4 D3/4 A2/4','D3/2 D3/4','G3/4 F#3/4 G3/4','F#3/4 D3/4 G2/8 G2/8','C3/4 D3/4 D3/4','G2/2']
check('wewish',[S,A,T,B],lambda k:1 if k==0 else 2 if k==16 else 3)
save({"id":"we-wish-you-a-merry-christmas","title":"We Wish You a Merry Christmas","subtitle":"","credits":"Trad. West Country｜arr. Arthur Sydney Warrell",
 "key":"G","mode":"major","time":[3,4],"tempo":130,"tempoText":"","pickupBeats":1,
 "order":[[0,16],[0,[8,2]]],
 "marks":[{"measure":8,"text":"Fine","at":"end"},{"measure":16,"text":"D.C. al Fine","at":"end"}],
 "sections":[{"name":"主歌","from":1,"to":8},{"name":"Good tidings","from":9,"to":16}],
 "staves":STAVES2,"layout":{"systems":[[0,4],[5,9],[10,16]],"pages":[3],"firstPage":1},
 "parts":SATB(S,A,T,B),"notes":"照譜上的 D.C. al Fine：唱到最後回到開頭，唱到 Fine 結束。主歌四段歌詞，播放一次是一段。"})

# ================= 最好的美事（C 大調 4/4，單旋律，兩處反覆各有一、二房）=================
m=[V('r/4 r/8. C4/16 C4/8. D4/16 E4/8 C4/8','來 稱 謝 耶 和','唯 耶 和 華 至'),V('G4/1~','華','高'),
   V('G4/4~ G4/8. C4/16 C4/8. D4/16 E4/8 C4/8','- 齊 歌 頌 你 至','- 工 作 極 大 -'),V('F4/4 E4/8. E4/16 D4/8 C4/8~ C4/4~','高 者 的 聖 名','心 思 何 其 深'),
   V('C4/4~ C4/8.~ C4/16 C4/8. D4/16 E4/8. C4/16','- 傳 揚 你 的','- 傳 揚 你 的'),V('F4/4 E4/8. E4/16 D4/8 C4/8~ C4/4','慈 愛 - 信 實','榮 耀 與 恆 久'),
   V('F4/4 E4/4 D4/8 C4/4 D4/8~','這 本 為 美 事'),'D4/1~','D4/4 r/4 r/2',
   V('F4/4 E4/4 D4/8 C4/4 G4/8~','- - - - -','是 極 美 的 事'),'G4/1~','G4/1',
   V('G4/4 C5/4 B4/4 C5/4','義 人 生 長','一 切 仇 敵'),V('A4/4 G4/4 F4/4 E4/4','如 香 柏 樹','都 要 滅 亡'),V('G4/4 C5/4 B4/4 C5/4','栽 於 耶 和','一 切 惡 念'),
   V('D5/4 C5/4 D5/4 E5/4','華 的 殿 中','也 要 離 散'),V('G4/4 C5/4 B4/4 C5/4','暮 年 時 候','你 已 高 舉'),V('A4/4 G4/4 F4/4 E4/4','仍 結 果 子','我 的 頭 角'),
   V('A4/2 G4/4 F#4/4','枝 葉 長'),V('G4/1','青'),V('A4/2 B4/2','- -','油 膏'),V('C5/2 D5/2','- -','的 角'),
   V('r/4 r/8. C4/16 C4/8. D4/16 E4/8 C4/8','齊 稱 頌 耶 和'),V('G4/1~','華'),V('G4/4~ G4/8. C4/16 C4/8. D4/16 E4/8 C4/8','- - 歌 頌 你 至'),
   V('F4/4 E4/8. E4/16 D4/8 C4/8~ C4/4~','高 者 的 尊 名'),V('C4/4~ C4/8.~ C4/16 C4/8. D4/16 E4/8. C4/16','- 傳 揚 你 的'),V('F4/4 E4/4 D4/8 C4/8 r/4','慈 愛 信 實'),
   V('F4/4 E4/4 D4/8 C4/4 C4/8~','最 好 的 美 事'),'C4/1']
# 連結線接進來的第一個音不算新的字：上面用 '-' 佔位的地方修正（V 以「非連結延續」計數，m3、m5、m25、m27 開頭的音是延續音）
def fix(s): return s
check('best',[m],lambda k:4)
save({"id":"zui-hao-de-mei-shi","title":"最好的美事","subtitle":"","credits":"詞、曲：金智娟（娃娃）",
 "key":"C","mode":"major","time":[4,4],"tempo":90,"tempoText":"",
 "order":[[1,9],[1,6],[10,12],[13,20],[13,18],[21,22],[23,30]],
 "repeats":[{"to":9},{"from":13,"to":20}],
 "voltas":[{"from":7,"to":9,"label":"1."},{"from":10,"to":12,"label":"2."},{"from":19,"to":20,"label":"1."},{"from":21,"to":22,"label":"2."}],
 "layout":{"systems":[[1,4],[5,9],[10,15],[16,22],[23,26],[27,30]],"pages":[6],"firstPage":1},
 "parts":[{"id":"M","name":"旋律","short":"M","voice":"female","measures":m}],
 "notes":"兩處反覆都照一房、二房唱：第一次唱第一行歌詞，第二次唱第二行。"})

# ================= 一同齊聲宣揚 Let's Proclaim（A 大調 4/4，單旋律）=================
def echo(s): return ' '.join('('+t.split('/')[0]+')/'+t.split('/')[1] for t in s.split())
v1=['C#5/4. B4/8 C#5/4 E5/4','B4/4. A4/8 B4/4 E5/4','A4/4. G#4/8 A4/4 D5/4','C#5/8 C#5/4 B4/8 A4/2']
w1=['耶 穌 降 生','普 天 同 慶','兩 千 年 前','為 你 為 我']; w2=['小 小 君 王','在 馬 槽 裡','天 使 天 軍','報 好 消 息']
m=['r/1','r/1','r/1','r/1']
for a,w in zip(v1,w1): m+=[V(a,w),V(echo(a),w)]
for a,w in zip(v1,w2): m+=[V(a,w),V(echo(a),w)]
m+=[V('r/4 E4/4 F#4/4 A4/4','讓 我 們'),V('C#5/8 C#5/4 B4/8 C#5/4 A4/4','一 同 齊 聲 宣'),V('E4/2. A4/8 G#4/8','揚 傳 報'),V('F#4/4. F#4/8 A4/4 D5/4','大 好 的 消'),
    V('C#5/2. A4/8 G#4/8','息 耶 穌'),V('F#4/8 F#4/8 F#4/8 G#4/8 A4/4 A4/8 B4/8','降 生 在 世 上 使 你'),V('C#5/8 D5/8 C#5/8 B4/8 A4/4 E4/8 E4/8','我 有 盼 - 望 黑 暗'),
    V('F#4/4. D5/8 D5/4 C#5/4','中 充 滿 亮'),V('B4/4 E4/4 F#4/4 A4/4','光 讓 我 們'),V('C#5/8 C#5/4 B4/8 C#5/4 A4/4','一 同 齊 聲 讚'),V('E4/2. A4/8 G#4/8','美 名 叫'),
    V('F#4/4. F#4/8 A4/4 D5/4','平 安 的 君'),V('C#5/2. A4/8 G#4/8','王 耶 穌'),V('F#4/8 F#4/8 F#4/8 G#4/8 A4/4 A4/8 B4/8','降 生 在 世 上 一 切'),
    V('C#5/8 D5/8 C#5/8 B4/8 A4/4 E4/8 E4/8','再 也 不 一 樣 So we'),V('F#4/2 D5/4 C#5/4','say, "Mer- ry'),V('B4/2. A4/8 G#4/8','Christ- mas" to-'),V('A4/4 r/4 r/2','day.')]
check('proclaim',[m],lambda k:4); assert len(m)==38
save({"id":"lets-proclaim","title":"一同齊聲宣揚","subtitle":"Let's Proclaim (Merry Christmas Today)","credits":"詞：游智婷 Sandy Yu｜曲：陳麒安 Andy Chen｜讚美之泉",
 "key":"A","mode":"major","time":[4,4],"tempo":126,"tempoText":"♩= 126，宣揚地、敬拜地",
 "order":[[5,20],[5,19],[21,38]],
 "repeats":[{"from":1,"to":4},{"from":5,"to":20}],
 "voltas":[{"from":20,"to":20,"label":"1."},{"from":21,"to":21,"label":"2."}],
 "marks":[{"measure":1,"text":"Intro"},{"measure":5,"text":"Verse"},{"measure":22,"text":"Chorus"}],
 "sections":[{"name":"主歌","from":5,"to":20},{"name":"副歌","from":22,"to":38}],
 "layout":{"systems":[[1,4],[5,12],[13,20],[21,26],[27,30],[31,34],[35,38]],"pages":[7],"firstPage":1},
 "parts":[{"id":"M","name":"旋律","short":"M","voice":"female","measures":m}],
 "notes":"前奏四小節不播放。主歌的回聲（小字）第二次才唱；和弦記號未放。"})

# ================= 好喜歡與你在一起 I Really Love To Be With You（降 B 大調 4/4，主旋律＋女低音＋男高音）=================
M=['G4/8 F#4/8 G4/8 C5/8~ C5/8 Bb4/8 A4/8 G4/8','F4/8 Bb4/8 D5/8 F5/8~ F5/8 D5/8 B4/8 G4/8','Eb5/4 D5/4 C5/8 Bb4/4 F4/8~',V('F4/2 Bb3/4 C4/4','- 謝 謝'),
   V('D4/4 D4/8 D4/8~ D4/4 Eb4/4','你 牽 著 我'),V('F4/4 r/4 D4/4 Bb3/4','手 高 山'),V('G4/4 G4/8 G4/8~ G4/4 A4/4','低 谷 陪 我'),V('Bb4/4 r/4 A4/4 G4/4','走 從 不'),V('F4/2 Bb4/2','放 棄'),
   V('Bb3/4 r/4 C4/4 D4/4','我 真 誠'),V('Eb4/4 Eb4/8 Eb4/8~ Eb4/4 D4/4','愛 我 接 納'),V('C4/4 r/4 Bb3/4 C4/4','我 一 起'),V('D4/4 D4/8 D4/8~ D4/4 Eb4/4','做 夢 一 起'),V('F4/4 r/4 D4/4 Bb3/4','笑 一 起'),
   V('G4/4 G4/8 G4/8~ G4/4 A4/4','敬 拜 和 禱'),V('Bb4/4 r/4 A4/4 G4/4','告 一 起'),V('F4/4 Bb4/2 Bb4/8 Bb4/8','慶 賀 每 個'),V('A4/4 Bb4/8 C5/8~ C5/4 A4/4','生 命 的 奇'),V('Bb4/1','蹟')]
CH=[('r/4 Bb4/4 Bb4/4 A4/4','r/4 G4/4 G4/4 F4/4','r/4 D4/4 D4/4 C4/4','好 喜 歡'),
    ('G4/4 G4/8 Eb4/8~ Eb4/4 D4/4','Eb4/4 Eb4/8 Bb3/8~ Bb3/4 Bb3/4','Bb3/4 Bb3/8 Bb3/8~ Bb3/4 D4/4','與 你 在 一'),
    ('C4/4 r/4 A4/4 G4/4','A3/4 r/4 F4/4 Eb4/4','C4/4 r/4 C4/4 Bb3/4','起 分 享'),
    ('F4/4 F4/8 D4/8~ D4/4 C4/4','D4/4 D4/8 A3/8~ A3/4 A3/4','A3/4 A3/8 F3/8~ F3/4 F3/4','生 活 分 享'),
    ('Bb3/4 r/4 G4/4 F4/4','G3/4 r/4 G4/4 F4/4','G3/4 r/4 Eb4/4 D4/4','愛 沒 有'),
    ('Eb4/4 Eb4/8 Eb4/8~ Eb4/4 D4/4','Eb4/4 Eb4/8 Eb4/8~ Eb4/4 D4/4','C4/4 C4/8 C4/8~ C4/4 Bb3/4','批 判 和 論'),
    ('C4/4 r/4 D4/4 Eb4/4','C4/4 r/4 Bb3/4 C4/4','A3/4 r/4 F3/4 G3/4','斷 心 完'),
    ('D4/2 Eb4/2','Bb3/2 C4/2','F3/2 G3/2','全 敞'),
    ('F4/4 Bb4/4 Bb4/4 A4/4','D4/4 G4/4 G4/4 F4/4','Bb3/4 D4/4 D4/4 C4/4','開 好 喜 歡'),
    ('G4/4 G4/8 Eb4/8~ Eb4/4 D4/4','Eb4/4 Eb4/8 Bb3/8~ Bb3/4 Bb3/4','Bb3/4 Bb3/8 Bb3/8~ Bb3/4 D4/4','與 你 在 一'),
    ('C4/4 r/4 A4/4 G4/4','A3/4 r/4 F4/4 Eb4/4','C4/4 r/4 C4/4 Bb3/4','起 像 耶'),
    ('F4/4 F4/8 C5/8~ C5/4 A4/8 Bb4/8~','D4/4 D4/8 F#4/8~ F#4/4 D4/8 G4/8~','A3/4 A3/8 F#4/8~ F#4/4 C4/8 D4/8~','穌 一 樣 地 愛'),
    ('Bb4/4 r/4 D4/4 F4/4','G4/4 r/4 D4/4 F4/4','D4/4 r/4 D4/4 F4/4','- 你 我'),
    ('F4/4 Eb4/8 Bb4/8~ Bb4/4 Bb4/4','F4/4 Eb4/8 G4/8~ G4/4 G4/4','F4/4 Eb4/8 Eb4/8~ Eb4/4 D4/4','不 孤 單 這'),
    ('G4/2 A4/2','Eb4/2 F4/2','Bb3/2 C4/2','裡 有'),('Bb4/1','F4/1','D4/1','愛')]
A=['r/1']*19; T=['r/1']*19
for m_,a_,t_,w_ in CH: M.append(V(m_,w_)); A.append(V(a_,w_)); T.append(V(t_,w_))
check('loveto',[M,A,T],lambda k:4); assert len(M)==35
save({"id":"i-really-love-to-be-with-you","title":"好喜歡與你在一起","subtitle":"I Really Love To Be With You","credits":"詞、曲：曾祥怡 Grace Tseng｜和聲編寫：吳瑋庭 Tina Wu｜讚美之泉",
 "key":"Bb","mode":"major","time":[4,4],"tempo":132,"tempoText":"♩= 132，喜樂地、熱情地",
 "marks":[{"measure":1,"text":"Intro"},{"measure":5,"text":"Verse"},{"measure":20,"text":"Chorus"}],
 "sections":[{"name":"前奏","from":1,"to":4},{"name":"主歌","from":5,"to":19},{"name":"副歌","from":20,"to":35}],
 "staffSets":{"solo":[{"clef":"treble","parts":["M"]}],"three":[{"clef":"treble","parts":["M"]},{"clef":"treble","parts":["A"]},{"clef":"treble8","parts":["T"]}]},
 "layout":{"systems":[[1,4,"solo"],[5,9,"solo"],[10,14,"solo"],[15,19,"solo"],[20,23,"three"],[24,27,"three"],[28,31,"three"],[32,35,"three"]],"pages":[5,3],"firstPage":1},
 "parts":[{"id":"M","name":"主旋律","short":"M","voice":"female","measures":M},{"id":"A","name":"女低音","short":"A","voice":"female","measures":A},{"id":"T","name":"男高音","short":"T","voice":"male","measures":T}],
 "notes":"前奏四小節是樂器旋律，照譜播放。副歌才有女低音與男高音。譜上註明錄音版本副歌升到 C 大調，這裡照譜面維持降 B 大調。和弦記號未放。"})

# ================= 歌單（順序照 2026-11-28 指定）=================
(OUT/'index.json').write_text(json.dumps({"site":"2026 福音音樂會歌譜專輯","songs":[
 {"id":"joy-to-the-world","title":"普世歡騰","sub":"Joy to the World・四部合唱・D 大調","file":"joy-to-the-world.json"},
 {"id":"lets-proclaim","title":"一同齊聲宣揚","sub":"Let's Proclaim・單旋律・A 大調","file":"lets-proclaim.json"},
 {"id":"o-come-all-ye-faithful","title":"齊來崇拜歌","sub":"O Come, All Ye Faithful・四部合唱・G 大調","file":"o-come-all-ye-faithful.json"},
 {"id":"o-holy-night","title":"聖善夜","sub":"O Holy Night・獨唱＋三部和聲・A 大調","file":"o-holy-night.json"},
 {"id":"zhu-sui-ran","title":"主雖然","sub":"His Small Voice・四部合唱・降 D 大調","file":"zhu-sui-ran.json"},
 {"id":"zui-hao-de-mei-shi","title":"最好的美事","sub":"單旋律・C 大調","file":"zui-hao-de-mei-shi.json"},
 {"id":"i-really-love-to-be-with-you","title":"好喜歡與你在一起","sub":"I Really Love To Be With You・主旋律＋兩部和聲・降 B 大調","file":"i-really-love-to-be-with-you.json"},
 {"id":"we-wish-you-a-merry-christmas","title":"We Wish You a Merry Christmas","sub":"四部合唱・G 大調","file":"we-wish-you-a-merry-christmas.json"}]},ensure_ascii=False,indent=1)+"\n",encoding='utf-8')
