#!/usr/bin/env python3
"""2026-12-19：依新版音樂會流程更新歌本。

  第 1 首 一同齊聲宣揚      A 大調 → G 大調
  第 2 首 普世歡騰          照 12/19 修改版：兩段中文歌詞＋一行英文
  第 3 首 齊來崇拜歌        照 12/19 修改版的四部合唱（兩段主歌、副歌中英文）
  第 4 首 耶穌祂愛你 所以有聖誕節   新增，簡譜，歌詞轉繁體，加吉他和弦
  第 6 首 我為你而來        新增，只放第一、二段歌詞，加吉他和弦
  第 7 首 最好的美事        加上歌名與出處（詩篇 92 篇）
  歌單 index.json           照音樂會流程排成八首，後面兩首備用歌
  每首歌的 lyricSheet       「歌詞」頁的分段與分行

用法：python3 practice/tools/build_batch_2026_12_19.py
"""
import json, re
from pathlib import Path

SONGS = Path(__file__).resolve().parent.parent / "songs"
LETTERS = "CDEFGAB"
NAT = [0, 2, 4, 5, 7, 9, 11]
DUR = {"1": 4, "2": 2, "4": 1, "8": .5, "16": .25, "32": .125}


def dump(name, data):
    (SONGS / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def tok_len(tok):
    head = tok.split(":")[0]
    d = head[head.rindex("/") + 1:].rstrip("~")
    trip = d.endswith("t"); d = d.rstrip("t")
    dot = d.endswith("."); d = d.rstrip(".")
    n = DUR[d] * (1.5 if dot else 1)
    return n * 2 / 3 if trip else n


def check(song):
    """每個聲部每小節的拍數要一樣，而且（弱起拍以外）要等於拍號。"""
    full = song["time"][0] * 4 / song["time"][1]
    ref = None
    for p in song["parts"]:
        lens = [round(sum(tok_len(t) for t in m.split()), 6) for m in p["measures"]]
        if ref is None:
            ref = lens
        assert lens == ref, f'{song["title"]}：{p["name"]} 的小節拍數和第一個聲部不同'
    off = 0 if song.get("pickupBeats") else 1
    odd = [i + off for i, n in enumerate(ref) if abs(n - full) > 1e-6 and not (i == 0 and song.get("pickupBeats"))]
    return odd


# ---------- 第 1 首：普世歡騰（12/19 修改版；音符和原本相同，歌詞改成兩段中文＋英文）----------
SONG1_S = [
    "D5/4:普|恩|Joy C#5/8.:世|典|to B4/16:歡|真|the",
    "A4/4.:騰|理|world! G4/8:救|主|The",
    "F#4/4:主|治|Lord E4/4:降|萬|is",
    "D4/4.:臨|方|come A4/8:大|萬|Let",
    "B4/4.:地|國|earth B4/8:接|萬|re-",
    "C#5/4.:她|民|ceive C#5/8:君|歡|her",
    "D5/4.:王|欣|King D5/8:惟|我|Let",
    "D5/8:願|主|ev- C#5/8 B4/8:眾|公|ery A4/8",
    "A4/8.:心|義|heart G4/16 F#4/8 D5/8:預|何|pre-",
    "D5/8:備|等|pare C#5/8 B4/8:地|榮|Him A4/8",
    "A4/8.:方|耀|room G4/16 F#4/8 F#4/8:諸|哦|And",
    "F#4/8:天|主|heav’n F#4/8:萬|愛|and F#4/8:物|真|na- F#4/16:歌|奇|ture G4/16",
    "A4/4.:唱|妙|sing G4/16:諸|哦|And F#4/16",
    "E4/8:天|主|heav’n E4/8:萬|愛|and E4/8:物|真|na- E4/16:歌|奇|ture F#4/16",
    "G4/4.:唱|妙|sing F#4/16:諸|哦|And E4/16",
    "D4/8:天|主|heav’n, D5/4:|愛 B4/8:諸|主|and",
    "A4/8.:天|愛|heav’n G4/16 F#4/8 G4/8:萬|何|and",
    "F#4/4:物|等|na- E4/4:歌|奇|ture",
    "D4/2:唱|妙|sing",
]


def song1():
    s = json.loads((SONGS / "joy-to-the-world.json").read_text(encoding="utf-8"))
    assert len(s["parts"][0]["measures"]) == len(SONG1_S)
    s["parts"][0]["measures"] = SONG1_S
    s["credits"] = "詞：Isaac Watts, 1719｜傳統詩歌 CD7-1"
    s["notes"] = "照 12/19 的修改版：兩段中文歌詞，第三行是英文。播放一次是一段，可用反覆練習重複。"
    dump("joy-to-the-world.json", s)
    return s


# ---------- 第 2 首：A 大調 → G 大調 ----------
def transpose_token(tok, semis, steps):
    def one(m):
        letter, acc, octv = m.group(1), m.group(2) or "", int(m.group(3))
        si = LETTERS.index(letter)
        midi = 12 * (octv + 1) + NAT[si] + {"": 0, "#": 1, "b": -1}[acc] + semis
        di = si + 7 * octv + steps                      # 音名跟著移幾度
        nsi, noct = di % 7, di // 7
        a = midi - (12 * (noct + 1) + NAT[nsi])
        assert -1 <= a <= 1, tok
        return LETTERS[nsi] + {0: "", 1: "#", -1: "b"}[a] + str(noct)
    head, sep, lyric = tok.partition(":")
    return re.sub(r"([A-G])(#|b)?(-?\d)", one, head) + sep + lyric


def song2():
    s = json.loads((SONGS / "lets-proclaim.json").read_text(encoding="utf-8"))
    if s["key"] == "A":
        for p in s["parts"]:
            p["measures"] = [" ".join(transpose_token(t, -2, -1) for t in m.split()) for m in p["measures"]]
        s["key"] = "G"
    s["notes"] = "原譜是 A 大調，這裡已降成 G 大調。前奏四小節不播放。主歌的回聲（小字）第二次才唱；和弦記號未放。"
    dump("lets-proclaim.json", s)
    return s


# ---------- 第 3 首：12/19 的四部合唱版 ----------
# [聲部 0-3（S A T B）, 起始拍, 長度（拍）, MIDI 音高]；第 0 拍是弱起拍
NOTES3 = [[0,0.0,1.0,67],[1,0.0,1.0,62],[2,0.0,1.0,59],[3,0.0,1.0,55],[0,1.0,2.0,67],[1,1.0,2.0,62],[2,1.0,2.0,59],[3,1.0,2.0,55],[0,3.0,1.0,62],[1,3.0,1.0,62],[2,3.0,1.0,59],[3,3.0,1.0,59],[0,4.0,1.0,67],[1,4.0,1.0,62],[2,4.0,1.0,59],[3,4.0,1.0,55],[0,5.0,2.0,69],[1,5.0,2.0,64],[2,5.0,2.0,60],[3,5.0,2.0,55],[0,7.0,2.0,62],[1,7.0,2.0,62],[2,7.0,2.0,57],[3,7.0,2.0,54],[0,9.0,1.0,71],[1,9.0,1.0,62],[2,9.0,1.0,55],[3,9.0,1.0,55],[0,10.0,1.0,69],[1,10.0,1.0,62],[2,10.0,1.0,57],[3,10.0,1.0,54],[0,11.0,1.0,71],[1,11.0,1.0,62],[2,11.0,1.0,55],[3,11.0,1.0,55],[0,12.0,1.0,72],[1,12.0,1.0,64],[2,12.0,1.0,55],[3,12.0,1.0,48],[0,13.0,2.0,71],[1,13.0,2.0,62],[2,13.0,2.0,55],[3,13.0,2.0,50],[0,15.0,1.0,69],[1,15.0,1.0,62],[2,15.0,1.0,54],[3,15.0,1.0,50],[0,16.0,1.0,67],[1,16.0,1.0,59],[2,16.0,1.0,55],[3,16.0,1.0,52],[0,17.0,2.0,67],[1,17.0,1.0,59],[2,17.0,2.0,55],[3,17.0,2.0,52],[1,18.0,1.0,61],[0,19.0,1.0,66],[1,19.0,1.0,62],[2,19.0,1.0,57],[3,19.0,1.0,50],[0,20.0,1.0,64],[1,20.0,1.0,61],[2,20.0,1.0,57],[3,20.0,1.0,45],[0,21.0,1.0,66],[1,21.0,1.0,62],[2,21.0,1.0,57],[3,21.0,1.0,50],[0,22.0,1.0,67],[1,22.0,1.0,62],[2,22.0,1.0,55],[3,22.0,1.0,47],[0,23.0,1.0,69],[1,23.0,1.0,62],[2,23.0,1.0,54],[3,23.0,1.0,42],[0,24.0,1.0,71],[1,24.0,1.0,62],[2,24.0,1.0,50],[3,24.0,1.0,43],[0,25.0,2.0,66],[1,25.0,2.0,62],[2,25.0,2.0,57],[3,25.0,2.0,45],[0,27.0,1.5,64],[1,27.0,1.5,61],[2,27.0,1.5,55],[3,27.0,1.5,45],[0,28.5,0.5,62],[1,28.5,0.5,62],[2,28.5,0.5,54],[3,28.5,0.5,50],[0,29.0,4.0,62],[1,29.0,4.0,62],[2,29.0,4.0,54],[3,29.0,4.0,50],[0,33.0,2.0,74],[1,33.0,2.0,62],[2,33.0,2.0,59],[3,33.0,2.0,59],[0,35.0,1.0,72],[1,35.0,0.5,64],[2,35.0,1.0,60],[3,35.0,1.0,57],[1,35.5,0.5,66],[0,36.0,1.0,71],[1,36.0,1.0,67],[2,36.0,1.0,62],[3,36.0,1.0,55],[0,37.0,2.0,72],[1,37.0,1.0,67],[2,37.0,2.0,60],[3,37.0,2.0,57],[1,38.0,1.0,66],[0,39.0,2.0,71],[1,39.0,2.0,67],[2,39.0,2.0,62],[3,39.0,2.0,55],[0,41.0,1.0,69],[1,41.0,1.0,62],[2,41.0,1.0,62],[3,41.0,1.0,54],[0,42.0,1.0,71],[1,42.0,1.0,62],[2,42.0,1.0,55],[3,42.0,1.0,55],[0,43.0,1.0,67],[1,43.0,1.0,64],[2,43.0,1.0,59],[3,43.0,1.0,52],[0,44.0,1.0,69],[1,44.0,1.0,64],[2,44.0,1.0,60],[3,44.0,1.0,48],[0,45.0,1.5,66],[1,45.0,2.0,62],[2,45.0,2.0,57],[3,45.0,2.0,50],[0,46.5,0.5,64],[0,47.0,1.0,62],[1,47.0,1.0,62],[2,47.0,1.0,54],[3,47.0,1.0,50],[0,48.0,1.0,67],[1,48.0,1.0,62],[2,48.0,1.0,59],[0,49.0,1.0,67],[1,49.0,7.0,62],[2,49.0,1.0,59],[0,50.0,1.0,66],[2,50.0,1.0,57],[0,51.0,1.0,67],[2,51.0,1.0,59],[0,52.0,1.0,69],[2,52.0,1.0,60],[0,53.0,2.0,67],[2,53.0,3.0,59],[0,55.0,1.0,62],[0,56.0,1.0,71],[1,56.0,1.0,62],[2,56.0,1.0,55],[0,57.0,1.0,71],[1,57.0,1.0,62],[2,57.0,1.0,55],[0,58.0,1.0,69],[1,58.0,1.0,62],[2,58.0,1.0,54],[0,59.0,1.0,71],[1,59.0,1.0,62],[2,59.0,1.0,55],[0,60.0,1.0,72],[1,60.0,1.0,62],[2,60.0,1.0,57],[0,61.0,2.0,71],[1,61.0,2.0,62],[2,61.0,2.0,55],[0,63.0,1.0,69],[1,63.0,1.0,62],[2,63.0,1.0,54],[0,64.0,1.0,71],[1,64.0,1.0,67],[2,64.0,1.0,62],[3,64.0,1.0,55],[0,65.0,1.0,72],[1,65.0,1.0,66],[2,65.0,1.0,62],[3,65.0,1.0,57],[0,66.0,1.0,71],[1,66.0,1.0,67],[2,66.0,1.0,62],[3,66.0,1.0,55],[0,67.0,1.0,69],[1,67.0,1.0,62],[2,67.0,1.0,57],[3,67.0,1.0,54],[0,68.0,1.0,67],[1,68.0,0.5,62],[2,68.0,1.0,57],[3,68.0,1.0,52],[1,68.5,0.5,61],[0,69.0,2.0,66],[1,69.0,2.0,62],[2,69.0,2.0,57],[3,69.0,1.0,50],[3,70.0,1.0,48],[0,71.0,1.0,67],[1,71.0,1.0,62],[2,71.0,2.0,55],[3,71.0,1.0,47],[0,72.0,1.0,72],[1,72.0,1.0,64],[3,72.0,1.0,48],[0,73.0,2.0,71],[1,73.0,2.0,62],[2,73.0,2.0,55],[3,73.0,2.0,50],[0,75.0,1.5,69],[1,75.0,1.5,62],[2,75.0,1.5,54],[3,75.0,1.5,50],[0,76.5,0.5,67],[1,76.5,0.5,59],[2,76.5,0.5,55],[3,76.5,0.5,43],[0,77.0,4.0,67],[1,77.0,4.0,59],[2,77.0,4.0,55],[3,77.0,4.0,43]]
SHARP = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
NOTE_VALS = [(4, "1"), (3, "2."), (2, "2"), (1.5, "4."), (1, "4"), (.5, "8"), (.25, "16")]
REST_VALS = [(4, "1"), (2, "2"), (1, "4"), (.5, "8"), (.25, "16")]

# 副歌的英文歌詞（排在第二行）：起始拍 → 音節
EN_REFRAIN = {48.0: "O", 49.0: "come,", 50.0: "let", 51.0: "us", 52.0: "a-", 53.0: "dore", 55.0: "Him,",
              56.0: "O", 57.0: "come,", 58.0: "let", 59.0: "us", 60.0: "a-", 61.0: "dore", 63.0: "Him,",
              64.0: "O", 65.0: "come,", 66.0: "let", 67.0: "us", 68.0: "a-", 69.0: "dore", 71.0: "Him,",
              73.0: "Christ,", 76.5: "the", 77.0: "Lord."}
# 女高音裡「不換字」的音（前一個字拖過來）：主歌三處、副歌兩處（拜 G→C、主 B→A）
MELISMA3 = {15.0, 22.0, 46.5, 72.0, 75.0}
# 同音連結線（聲部, 起始拍）：照修改版譜上的弧線
TIES3 = {(1, 13.0), (3, 13.0), (1, 21.0), (1, 73.0), (3, 73.0)}
# 中文歌詞（照 12/19 修改版）：第一段 33 字、第二段 33 字、副歌 24 字
ZH_V1 = "齊來宗主信徒快樂又歡欣齊來一齊來大家上伯利恆來朝見聖嬰天使王已降生"
ZH_V2 = "天使結成樂隊歡然同歌唱光明眾天軍來高聲同讚揚至高的處所榮耀歸與君王"
ZH_REFRAIN = "齊來虔誠同敬拜" * 3 + "主基督"


def split_vals(n, vals):
    out = []
    while n > 1e-6:
        for v, code in vals:
            if v <= n + 1e-6:
                out.append(code); n -= v; break
    return out


def song3():
    bounds = [(0.0, 1.0)] + [(1.0 + 4 * k, 5.0 + 4 * k) for k in range(20)]
    s_starts = sorted(n[1] for n in NOTES3 if n[0] == 0)
    verse_slots = [b for b in s_starts if b < 48 and b not in MELISMA3]
    refr_slots = [b for b in s_starts if b >= 48 and b not in MELISMA3]
    assert len(verse_slots) == 33 and len(refr_slots) == 24 and len(ZH_V1) == 33 and len(ZH_V2) == 33 and len(ZH_REFRAIN) == 24
    zh = {}
    for i, b in enumerate(verse_slots):
        zh[b] = (ZH_V1[i] if i < len(ZH_V1) else "", ZH_V2[i] if i < len(ZH_V2) else "")
    for i, b in enumerate(refr_slots):
        zh[b] = (ZH_REFRAIN[i] if i < len(ZH_REFRAIN) else "", EN_REFRAIN.get(b, ""))

    def lyric(b):
        a, e = zh.get(b, ("", ""))
        if not a and not e:
            return ""
        return ":" + (a + "|" + e.replace(" ", "_") if e else a)

    parts = []
    for v, (pid, name, voice) in enumerate([("S", "女高音", "female"), ("A", "女低音", "female"), ("T", "男高音", "male"), ("B", "男低音", "male")]):
        notes = sorted((n[1], n[2], n[3]) for n in NOTES3 if n[0] == v)
        measures = []
        for a, z in bounds:
            toks, pos = [], a
            for st, ln, midi in notes:
                lo, hi = max(st, a), min(st + ln, z)
                if hi - lo <= 1e-6:
                    continue
                if lo - pos > 1e-6:
                    toks += ["r/" + c for c in split_vals(lo - pos, REST_VALS)]
                codes = split_vals(hi - lo, NOTE_VALS)
                name_ = SHARP[midi % 12] + str(midi // 12 - 1)
                for k, c in enumerate(codes):
                    tie = k < len(codes) - 1 or st + ln > hi + 1e-6 or (k == len(codes) - 1 and (v, st) in TIES3)
                    first = k == 0 and abs(lo - st) < 1e-6
                    toks.append(f"{name_}/{c}{'~' if tie else ''}" + (lyric(st) if v == 0 and first else ""))
                pos = hi
            if z - pos > 1e-6:
                toks += ["r/" + c for c in split_vals(z - pos, REST_VALS)]
            measures.append(" ".join(toks))
        parts.append({"id": pid, "name": name, "short": pid, "voice": voice, "measures": measures})

    s = {
        "id": "o-come-all-ye-faithful", "title": "齊來崇拜歌", "subtitle": "O Come, All Ye Faithful",
        "credits": "詞曲：John F. Wade, 1743｜四部合唱",
        "key": "G", "mode": "major", "time": [4, 4], "tempo": 94, "tempoText": "♩= 94", "pickupBeats": 1,
        "sections": [{"name": "主歌", "from": 1, "to": 12}, {"name": "副歌", "from": 13, "to": 20}],
        "staves": [{"clef": "treble", "parts": ["S", "A"]}, {"clef": "bass", "parts": ["T", "B"], "lyrics": False}],
        "marks": [{"measure": 13, "text": "副歌"}],
        "layout": {"systems": [[0, 4], [5, 8], [9, [12, 3]], [[12, 3], [16, 3]], [[16, 3], 20]], "pages": [5], "firstPage": 1},
        "parts": parts,
        "notes": "照 12/19 的修改版。主歌兩段；副歌第一行中文、第二行英文。副歌前三句男低音休息。",
    }
    dump("o-come-all-ye-faithful.json", s)
    return s


# ---------- 第 4 首：耶穌祂愛你 所以有聖誕節（簡譜，1=C）----------
CHORUS_A = "E4/8:叮 E4/8:叮 E4/4:噹 E4/8:叮 E4/16:叮 E4/16~:噹 E4/4"
CHORUS_B = "E4/8:鈴 G4/8:聲 C4/8:多 D4/8:響 E4/2:亮"
SONG4 = [
    # 前奏
    "E5/8 D5/8 C5/8 B4/8 B4/8 C5/8 E5/8 D5/8",
    "A4/4 C5/4 B4/4. F#4/8",
    "A4/4. G4/8~ G4/4. E4/16 F4/16",
    "G4/8. F4/16~ F4/8 E4/8 C4/4 D4/4",
    "E4/2. E4/8 F4/8",
    "G4/8. F4/16~ F4/8 E4/8 C4/4 D4/4",
    "C4/1~",
    # 主歌
    "C4/2 r/8 C4/8:耶 C4/8:穌 D4/8:祂",
    "E4/4:愛 G3/4:你 r/8 G3/8:所 F4/8:以 E4/8:祂",
    "D4/4:願 G3/4:意 r/8 C4/8:從 C4/8:天 D4/8:上",
    "E4/8:為 D#4/8:你 E4/8:降 D#4/8:生 E4/8:小 D#4/8:小 E4/8:馬 F4/8:槽",   # 原譜只在第一個 2 標升記號，同小節內持續有效
    "G4/2:裡 r/8 C4/8:耶 C4/8:穌 D4/8:祂",
    "E4/4:愛 A3/4:你 r/8 A3/8:所 F4/8:以 E4/8:祂",
    "D4/4:願 G3/4:意 r/8 C4/8:為 C4/8:我 D4/8:們",
    "E4/8:帶 D#4/8:來 E4/8:盼 C4/8:望 D4/8:平 C4/8:安 D4/8:的 B3/8:消",
    "C4/2:息 r/8 C4/8:耶 C5/8:穌 B4/8:祂",
    "A4/4:愛 C4/4:你 r/8 C4/8:所 B4/8:以 A4/8:祂",
    "G4/4:願 C4/4~:意 C4/4 D4/8:代 E4/8:替",
    "F4/8:你 E4/16:我 F4/16~:的 F4/8 G4/8:罪 A4/8:獻 G4/8:上 E4/8:祂 D4/8:自",
    "E4/8:己 G4/8~ G4/4 r/8 C4/8:耶 C5/8:穌 B4/8:祂",
    "A4/4:愛 C4/4:你 r/8 C4/8:所 B4/8:以 A4/8:有",
    "G4/4:聖 B4/4:誕 C5/4.:節 E4/8:祂",
    "F4/8:要 E4/16:把 F4/16~:愛 F4/8 A3/8:的 E4/8:禮 D4/8:物 C4/8:送 B3/8:給",
    "C4/2:你 r/8 C4/8:所 C4/8:以 D4/8:唱",
    # 副歌
    CHORUS_A,
    CHORUS_B,
    "F4/8:你 F4/8:看 F4/8:祂 F4/8:呀 F4/8:不 E4/8:避 E4/8:風 E4/8:霜",
    "E4/8:面 D4/8:容 D4/8:多 C4/8:麼 D4/4:慈 G4/4:祥",
    CHORUS_A,
    CHORUS_B,
    "F4/8:祂 F4/8:給 F4/8:我 F4/8:們 F4/8:帶 E4/8:來 E4/8:幸 E4/8:福",
    "G4/8:大 G4/8:家 F4/8:喜 D4/8:洋 C4/2:洋",                                   # 一房 → D.C.
    "G4/8:大 G4/8:家 F4/8:喜 D4/8:洋 C4/8:洋 C4/8:所 C4/8:以 D4/8:唱",          # 二房 → 反覆副歌
    "G4/4:大 G4/4:家 A4/4:喜 B4/4:洋",                                           # 三房
    "C5/1:洋",
]


def chord_list(text):
    """『小節: 和弦@第幾拍 …』一行一小節；拍從 1 起算，存檔時換成從小節開頭算起的拍數。"""
    out = []
    for line in text.strip().splitlines():
        m, rest = line.split(":")
        for item in rest.split():
            name, _, beat = item.rpartition("@")
            out.append([int(m), float(beat) - 1 if "." in beat else int(beat) - 1, name])
    return out


# 和弦照原譜的位置（主要那一行）
CHORDS4 = chord_list("""
1: C@1 Em7@3
2: F#m7b5@1 B7@3
3: Em7@1 A7@3
4: Dm7@1 G@3
5: A@1
6: Dm7@1 G@3
7: C@1 F/G@3
8: C@1 F/G@3
9: C@1
10: G/B@1
11: Am7@1 (G#dim)@3
12: Gm7@1 C7@3
13: Fmaj7@1
14: Em7@1 Am7@3
15: Dm7@1 G@3
16: C@1 Bb/C@3
17: F@1 G/F@3
18: Em7@1 Am7@3 (A7)@4
19: Dm7@1 G7@3
20: Gm7@1 C7@3
21: F#m7b5@1 B7@3
22: Em7@1 Am7@3
23: Dm7@1 G7@3
24: C@1 F/G@3
25: C@1 G/B@3
26: Gm/Bb@1 F/A@3
27: Dm@1 C/E@3
28: D/F#@1 G@3
29: Am@1 E/G#@3
30: C/G@1 F#m7b5@3
31: F@1 C/E@3
32: Dm7@1 G@2 C@3
33: Dm7@1 G@2 C@3
34: Dm7@1 G@3
35: C@1
""")
# 原譜副歌上面括號那一行：第一遍用的和弦
CHORDS4_FIRST = chord_list("""
25: C@1 G/B@3
26: Am7@1 C/G@3
27: F@1 C/E@3
28: Dm@1 G@3
29: C@1 G/B@3
30: Am7@1 C/G@3
""")


def song4():
    s = {
        "id": "jesus-loves-you-christmas", "title": "耶穌祂愛你 所以有聖誕節", "subtitle": "小時光樂團（2015）",
        "credits": "詞：顏雨軒、陳意馨、劉怡芳｜曲：顏雨軒、陳德霖",
        "key": "C", "mode": "major", "time": [4, 4], "tempo": 90, "tempoText": "♩= 90",
        "notation": "jianpu",
        "order": [[1, 32], [1, 31], [33, 33], [25, 31], [34, 35]],
        "repeats": [{"from": 25, "to": 33}],
        "voltas": [{"from": 32, "to": 32, "label": "1."}, {"from": 33, "to": 33, "label": "2."}, {"from": 34, "to": 35, "label": "3."}],
        "marks": [{"measure": 25, "text": "Chorus"}, {"measure": 32, "text": "D.C.", "at": "end"}],
        "sections": [{"name": "前奏", "from": 1, "to": 7}, {"name": "主歌", "from": 8, "to": 24}, {"name": "副歌", "from": 25, "to": 32}],
        "layout": {"systems": [[1, 6], [7, 11], [12, 15], [16, 19], [20, 23], [24, 27], [28, 31], [32, 35]], "pages": [8], "firstPage": 1},
        "chords": CHORDS4,
        "chordsAlt": {"label": "第一遍", "items": CHORDS4_FIRST},
        "parts": [{"id": "M", "name": "旋律", "short": "M", "voice": "female", "measures": SONG4}],
        "notes": "照原譜（C 調簡譜）轉寫，歌詞改成繁體，指耶穌的「他」寫成「祂」。走法：唱到一房後 D.C. 回開頭，第二次進二房，再反覆副歌進三房結束。吉他和弦照原譜；副歌上面括號那一行是第一遍用的和弦。",
    }
    dump("jesus-loves-you-christmas.json", s)
    return s


# ---------- 第 6 首：我為你而來（只放第一、二段歌詞）----------
SONG6 = [
    "A4/4 G4/4 E4/4 C4/8 D4/8~",
    "D4/8 C4/2 r/4.",
    "A4/4:神|虛 G4/4:差|心 E4/4:派|的 C4/8:愛|人 D4/8~:子|有",
    "D4/8 C4/2:來|福 r/4.",
    "C4/4:免|來 E4/4:除|天 D4/4:我|國 E4/8:的|裡 E4/8~:債|住",
    "E4/2. r/4",
    "A4/4:救|飢 G4/4:我|渴 E4/4:脫|慕 C4/8:離|義 D4/8~:迫|有",
    "D4/8 C4/2:害|福 r/4.",
    "C4/4:賜|身 E4/4:恩|心 G4/4:典|靈 A4/8:慈|飽 A4/8~:愛|足",
    "A4/4 r/4 E4/4:賜|主 G4/4:我|說",
    "r/4 A4/8:喜|他 G4/8:樂|心 F4/4:心|柔 A4/4:靈|和",
    "r/4 G4/8:癒|當 F4/8:我|負 E4/4:疾|他 G4/4:病|軛",
    "r/4 F4/8:得|內 E4/8:神|心 D4/4:的|得 C4/4:憐|平",
    "E4/4:憫|和 r/4 E4/4:要|要 G4/4:我|去",
    "r/4 A4/8:莫|使 G4/8:再|人 F4/4:懷|和 A4/4:疑|睦",
    "r/4 G4/8:只|像 F4/8:需|光 E4/4:相|照 G4/4:信|路",
    "r/4 F4/8:主|神 E4/8:為|兒 D4/4:我|女 C4/4:降|蒙",
    "G4/2.:臨|福 r/4",
    "C5/4:我 B4/4:為 C5/4:你 G4/8:而 E4/8~:來",
    "E4/4 G4/2 r/4",
    "A4/4:帶 G4/4:給 A4/4:你 C5/8:真 G4/8~:愛",
    "G4/2 r/4 G4/4:我",
    "A4/4:是 G4/8:世 A4/4:上 r/4.",
    "G4/4:的 F4/8:亮 G4/4:光 r/4.",
    "F4/4:你 E4/8:信 D4/4.:我 G4/4:名",
    "G4/4:永 G4/4:生 A4/4:永 B4/4:在",
    "C5/4:我 B4/4:為 C5/4:你 G4/8:而 E4/8~:來",
    "E4/4 G4/2 r/4",
    "A4/4:擁 G4/4:抱 A4/4:你 C5/8:入 G4/8~:懷",
    "G4/2 r/4 G4/4:天",
    "A4/4:國 G4/8:的 A4/4:門 r/4.",
    "G4/4:為 F4/8:你 G4/4:開 r/4.",
    "F4/4:我 A4/4:為 C5/4:你 B4/8:而 C5/8~:來",
    "C5/1",
]


CHORDS6 = chord_list("""
1: Am@1
2: Am@1
3: Am7@1
4: Fmaj7(add9)@1
5: Dm7@1 G@3
6: Am7@1
7: Am7@1
8: Fmaj7(add9)@1
9: Dm7@1 G@3
10: Am@1 G@4
11: F@1 G@3
12: Em@1 Am@3
13: Dm@1
14: Am@1
15: F@1 G@3
16: Em@1 Am@3
17: Dm@1
18: G@1
19: C@1
20: Em@1
21: F@1 G@3
22: C@1
23: F@1
24: Em@1
25: Dm@1
26: G@1
27: C@1
28: Em@1
29: F@1 G@3
30: C@1
31: F@1
32: Em@1
33: Dm@1 G@3
34: C@1
""")


def song6():
    s = {
        "id": "i-came-for-you", "title": "我為你而來", "subtitle": "",
        "credits": "曲：Stephen T. Landry、賴嘉宏｜詞：陳福龍、劉昌瑋｜取材自路加福音（李欣輯 講道）",
        "key": "C", "mode": "major", "time": [4, 4], "tempo": 115, "tempoText": "♩= 115",
        "order": [[1, 34], [3, 34]],
        "marks": [{"measure": 1, "text": "Intro"}, {"measure": 3, "text": "Verse"}, {"measure": 11, "text": "Pre-Chorus"}, {"measure": 19, "text": "Chorus"}, {"measure": 26, "text": "(stop chord)", "at": "end"}],
        "chords": CHORDS6,
        "sections": [{"name": "主歌", "from": 3, "to": 10}, {"name": "導歌", "from": 11, "to": 18}, {"name": "副歌", "from": 19, "to": 34}],
        "layout": {"systems": [[1, 6], [7, 10], [11, 14], [15, 18], [19, 22], [23, 26], [27, 30], [31, 34]], "pages": [8], "firstPage": 1},
        "parts": [{"id": "M", "name": "旋律", "short": "M", "voice": "female", "measures": SONG6}],
        "notes": "音樂會只唱第一、二段，所以只放這兩段歌詞（原譜有三段）。播放時前奏兩小節之後，第一段唱到副歌結束再接第二段。吉他和弦照原譜；原譜的 F（NAT7、add9）這裡寫成 Fmaj7(add9)。",
    }
    dump("i-came-for-you.json", s)
    return s


# ---------- 第 7 首：最好的美事（加歌名與出處）----------
def song7():
    s = json.loads((SONGS / "zui-hao-de-mei-shi.json").read_text(encoding="utf-8"))
    s["title"] = "最好的美事"
    s["subtitle"] = "詩篇 92 篇"
    s["credits"] = "詞、曲：金智娟（娃娃）｜出處：詩篇 92 篇"
    dump("zui-hao-de-mei-shi.json", s)
    return s


# ---------- 歌單：照音樂會流程 ----------
# 12/19 晚上改順序：開場先唱《一同齊聲宣揚》，再接《普世歡騰》、《齊來崇拜歌》（後兩首純人聲）。
INDEX = {
    "site": "2026 聖誕福音音樂會・電子歌本",
    "songs": [
        {"id": "lets-proclaim", "title": "一同齊聲宣揚", "sub": "Let's Proclaim・單旋律・G 大調（已降調）", "file": "lets-proclaim.json",
         "before": ["開場經文：路加福音 2:8–14", "開場詩歌"]},
        {"id": "joy-to-the-world", "title": "普世歡騰", "sub": "Joy to the World・四部合唱・D 大調・純人聲", "file": "joy-to-the-world.json"},
        {"id": "o-come-all-ye-faithful", "title": "齊來崇拜歌", "sub": "O Come, All Ye Faithful・四部合唱・G 大調・純人聲", "file": "o-come-all-ye-faithful.json"},
        {"id": "jesus-loves-you-christmas", "title": "耶穌祂愛你 所以有聖誕節", "sub": "簡譜・C 調・有吉他和弦", "file": "jesus-loves-you-christmas.json"},
        {"id": "zhu-sui-ran", "title": "主雖然", "sub": "His Small Voice・四部合唱・降 D 大調・純人聲", "file": "zhu-sui-ran.json",
         "before": ["主持人開場", "生命故事分享：菁菁"]},
        {"id": "i-came-for-you", "title": "我為你而來", "sub": "單旋律・C 大調・有吉他和弦・只唱第一、二段", "file": "i-came-for-you.json",
         "before": ["詩歌創作分享：Steve"]},
        {"id": "zui-hao-de-mei-shi", "title": "最好的美事", "sub": "詩篇 92 篇・單旋律・C 大調", "file": "zui-hao-de-mei-shi.json",
         "before": ["詩歌創作分享：娃娃（金智娟）"]},
        {"id": "i-really-love-to-be-with-you", "title": "好喜歡與你在一起", "sub": "I Really Love To Be With You・主旋律＋兩部和聲・降 B 大調", "file": "i-really-love-to-be-with-you.json",
         "before": ["信息短講：Kevin 牧師"]},
        # 備用歌：不在流程裡，需要時才唱
        {"id": "o-holy-night", "title": "聖善夜", "sub": "O Holy Night・獨唱＋三部和聲・A 大調", "file": "o-holy-night.json",
         "spare": True, "before": ["備用歌（需要時才唱）"]},
        {"id": "we-wish-you-a-merry-christmas", "title": "We Wish You a Merry Christmas", "sub": "四部合唱・G 大調", "file": "we-wish-you-a-merry-christmas.json",
         "spare": True},
    ],
}

# ---------- 「歌詞」頁：每首歌怎麼分段、分行 ----------
# 每一段：name 段名；line 用第幾行歌詞（0 起算）；lines 每一行由幾個樂句組成、每個樂句幾個音節。
# 同一行歌詞會接著上一段往下取；skip 指定從第幾個音節開始。沒有 lines 的是提示（例如「再唱副歌」）。
V = "第一段 第二段 第三段 第四段".split()
AGAIN = {"name": "再唱副歌"}
LYRIC_SHEETS = {
    "joy-to-the-world.json": [
        {"name": V[0], "line": 0, "lines": [[4, 4], [6], [8], [6], [6], [2, 6]]},
        {"name": V[1], "line": 1, "lines": [[4, 4], [6], [4, 4], [6], [6], [3, 6]]},
        {"name": "English", "line": 2, "lines": [[4, 4], [6], [8], [6], [6], [2, 6]]},
    ],
    "lets-proclaim.json": [
        {"name": "主歌", "line": 0, "lines": [[4, 4], [4, 4], [4, 4], [4, 4]]},
        {"name": "副歌", "line": 0, "lines": [[9], [7], [7], [6], [7], [9], [7], [7], [7], [9]]},
    ],
    "o-come-all-ye-faithful.json": [
        {"name": V[0], "line": 0, "lines": [[6, 5], [5, 6], [5, 6]]},
        {"name": "副歌", "line": 0, "lines": [[7], [7], [7], [3]]},
        {"name": "副歌（English）", "line": 1, "skip": 33, "lines": [[7], [7], [7], [3]]},
        {"name": V[1], "line": 1, "skip": 0, "lines": [[6, 5], [5, 6], [5, 6]]},
        AGAIN,
    ],
    "jesus-loves-you-christmas.json": [
        {"name": "主歌", "line": 0, "lines": [[5, 5], [12], [5, 5], [12], [5, 5], [11], [5, 6], [10]]},
        {"name": "副歌", "line": 0, "lines": [[3], [3, 3, 5], [8, 6], [3, 3, 5], [8, 5]]},
    ],
    "zhu-sui-ran.json": [
        {"name": "第一遍（合唱）", "line": 0, "skip": 0, "lines": [[10], [10], [9], [9], [11], [10], [6, 4], [7]]},
        {"name": "第二遍（獨唱＋合唱）", "note": "歌詞和第一遍相同，從頭再唱一次。"},
        {"name": "結尾（合唱）", "line": 0, "skip": 152, "lines": [[11], [10], [6, 4], [7]]},
    ],
    "i-came-for-you.json": [
        {"name": V[0], "line": 0, "lines": [[6, 5], [6, 5], [2, 4, 4, 5], [2, 4, 4, 5]]},
        {"name": "副歌", "line": 0, "lines": [[5, 5], [4, 3], [4, 4], [5, 5], [4, 3], [5]]},
        {"name": V[1], "line": 1, "lines": [[6, 5], [6, 5], [2, 4, 4, 5], [2, 4, 4, 5]]},
        AGAIN,
    ],
    # 12/20：照歌詞投影片改成主歌一、主歌二、副歌唱兩遍再結尾（歌詞與 order 已直接改在資料檔）
    # 12/20 下午：第 9 小節只留一拍、接回第 1 小節的第二拍；刪掉原第 12 小節，直接進副歌（也是直接改在資料檔，小節重新編號）
    "zui-hao-de-mei-shi.json": [
        {"name": "主歌一", "line": 0, "lines": [[6], [9], [9], [5]]},
        {"name": "主歌二", "line": 1, "lines": [[6], [4, 5], [9], [5]]},
        {"name": "副歌", "line": 0, "lines": [[4, 4], [8], [4, 4], [4]]},
        {"name": "副歌（下半）", "line": 1, "lines": [[4, 4], [4, 4], [4, 4], [4]]},
        {"name": "再唱一遍", "note": "從主歌一唱到副歌，再唱一遍。"},
        {"name": "結尾", "line": 0, "lines": [[6], [9], [9], [5]]},
    ],
    "i-really-love-to-be-with-you.json": [
        {"name": "主歌", "line": 0, "lines": [[7], [7], [5], [4, 3], [4, 3], [7], [11]]},
        {"name": "副歌", "line": 0, "lines": [[8], [4, 3], [7], [5], [8], [7], [5, 4]]},
    ],
    "o-holy-night.json": [
        {"name": "主歌", "line": 0, "lines": [[4, 7], [4, 6], [4, 7], [6, 4]]},
        {"name": "導歌", "line": 0, "lines": [[5, 6], [5, 6]]},
        {"name": "副歌", "line": 0, "lines": [[4, 7], [4, 6], [4, 6]]},
    ],
    "we-wish-you-a-merry-christmas.json": [
        {"name": V[0], "line": 0, "lines": [[8], [8], [8], [6]]},
        {"name": "副歌", "line": 0, "lines": [[10], [12]]},
        {"name": V[1], "line": 1, "lines": [[8], [8], [8], [5]]},
        {"name": V[2], "line": 2, "lines": [[8], [8], [8], [5]]},
        {"name": V[3], "line": 3, "lines": [[6], [6], [6], [6]]},
    ],
}


def lyric_stream(song, k):
    out = []
    for m in song["parts"][0]["measures"]:
        for tok in m.split():
            head, sep, ly = tok.partition(":")
            if not ly or (head.startswith("(") and "|" not in head.split("/")[0]):   # 括號的音（第二次才唱的回聲）不算
                continue
            v = (ly.split("|") + [""] * 8)[k].replace("_", " ")
            if v:
                out.append(v)
    return out


def join_syllables(seg):
    cjk = lambda c: ord(c) > 0x2E7F
    out = ""
    for i, x in enumerate(seg):
        if i == 0:
            out = x
        elif seg[i - 1].endswith("-"):
            out = out[:-1] + x
        else:
            out += ("" if cjk(seg[i - 1][-1]) or cjk(x[0]) else " ") + x
    return out


def lyric_sections(song):
    """和網頁同樣的做法，把歌詞排成一段一段、一行一行，用來檢查。"""
    cur, cache, res = {}, {}, []
    for e in song["lyricSheet"]:
        if "lines" not in e:
            res.append((e["name"], None)); continue
        k = e.get("line", 0); st = cache.setdefault(k, lyric_stream(song, k)); i = e.get("skip", cur.get(k, 0))
        lines = []
        for ln in e["lines"]:
            row = []
            for n in ln:
                assert i + n <= len(st), f'{song["title"]}「{e["name"]}」音節不夠：要到第 {i + n} 個，只有 {len(st)} 個'
                row.append(join_syllables(st[i:i + n])); i += n
            lines.append(row)
        cur[k] = i; res.append((e["name"], lines))
    return res, {k: (cur.get(k, 0), len(v)) for k, v in cache.items()}


def add_lyric_sheets(show=False):
    for fn, spec in LYRIC_SHEETS.items():
        s = json.loads((SONGS / fn).read_text(encoding="utf-8"))
        s["lyricSheet"] = spec
        res, used = lyric_sections(s)
        dump(fn, s)
        print(f'歌詞頁 {s["title"]}：' + "、".join(f"{n}{'' if l is None else '(' + str(len(l)) + ' 行)'}" for n, l in res) + "　各行歌詞用到/共有：" + str(used))
        if show:
            for n, l in res:
                print("  [" + n + "]", "" if l is None else " / ".join("　".join(r) for r in l))


if __name__ == "__main__":
    for f in (song1, song2, song3, song4, song6, song7):
        s = f()
        odd = check(s)
        print(f'{s["title"]:　<14} {s["key"]} {len(s["parts"])} 部 {len(s["parts"][0]["measures"])} 小節' + (f"　拍數和拍號不同的小節：{odd}" if odd else "　拍數 OK"))
    dump("index.json", INDEX)
    import sys
    add_lyric_sheets(show="--show-lyrics" in sys.argv)
    for e in INDEX["songs"]:
        s = json.loads((SONGS / e["file"]).read_text(encoding="utf-8"))
        check(s)
    print("歌單：", "、".join(e["title"] for e in INDEX["songs"]))
