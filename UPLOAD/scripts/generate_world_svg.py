# -*- coding: utf-8 -*-
"""生成第二专题（世界现代设计史流派）的局部知识图谱 SVG，含跨专题关联子图。"""
import json, math, os, random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
TOPIC = os.path.join(DATA, "topics", "world-modern")
OUT = os.path.join(BASE, "screenshots")

# 合并两个专题的实体与关系
with open(os.path.join(DATA,"entities.json"),encoding="utf-8") as f: E1 = {e["id"]:e for e in json.load(f)["entities"]}
with open(os.path.join(TOPIC,"entities.json"),encoding="utf-8") as f: E2 = {e["id"]:e for e in json.load(f)["entities"]}
E = {**E1, **E2}
with open(os.path.join(DATA,"relations.json"),encoding="utf-8") as f: R1 = json.load(f)["relations"]
with open(os.path.join(TOPIC,"relations.json"),encoding="utf-8") as f: R2 = json.load(f)["relations"]
R = R1 + R2

COLORS = {"person":"#4c78a8","artifact":"#f58518","concept":"#54a24b",
          "document":"#b279a2","movement":"#e45756","event":"#72b7b2"}
TYPE_CN = {"person":"人物","artifact":"作品","concept":"概念","document":"文献","movement":"流派/制度","event":"事件"}

def layout(nodes, links, seed=42, W=1400, H=900):
    random.seed(seed)
    n = len(nodes)
    pos = {}
    for i, nid in enumerate(nodes):
        a = 2*math.pi*i/n - math.pi/2
        pos[nid] = [W/2 + math.cos(a)*min(W,H)*0.32, H/2 + math.sin(a)*min(W,H)*0.32]
    for it in range(300):
        disp = {i:[0.0,0.0] for i in nodes}
        for i in range(n):
            for j in range(i+1,n):
                a,b = nodes[i],nodes[j]
                dx,dy = pos[a][0]-pos[b][0], pos[a][1]-pos[b][1]
                d2 = max(dx*dx+dy*dy, 50); d = math.sqrt(d2)
                f = 6000/d2
                disp[a][0]+=dx/d*f; disp[a][1]+=dy/d*f
                disp[b][0]-=dx/d*f; disp[b][1]-=dy/d*f
        for l in links:
            a,b = l["subject"],l["object"]
            if a not in pos or b not in pos: continue
            dx,dy = pos[b][0]-pos[a][0], pos[b][1]-pos[a][1]
            d = max(math.sqrt(dx*dx+dy*dy),1); f = (d-160)*0.02
            disp[a][0]+=dx/d*f; disp[a][1]+=dy/d*f
            disp[b][0]-=dx/d*f; disp[b][1]-=dy/d*f
        for nid in nodes:
            disp[nid][0] += (W/2-pos[nid][0])*0.008
            disp[nid][1] += (H/2-pos[nid][1])*0.008
        step = 30*(1-it/300)+2
        for nid in nodes:
            m = max(abs(disp[nid][0]),abs(disp[nid][1]),1)
            pos[nid][0] += disp[nid][0]/m*step
            pos[nid][1] += disp[nid][1]/m*step
            pos[nid][0] = max(95,min(W-95,pos[nid][0]))
            pos[nid][1] = max(85,min(H-90,pos[nid][1]))
    return pos

def esc(s): return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def svg_output(title, subtitle, node_ids, rel_filter, filename, seed=42, cross=False):
    nodes = [n for n in node_ids if n in E]
    links = [l for l in R if l["subject"] in nodes and l["object"] in nodes and rel_filter(l)]
    W,H = 1400,900
    pos = layout(nodes,links,seed,W,H)
    deg = {n:0 for n in nodes}
    for l in links:
        deg[l["subject"]]=deg.get(l["subject"],0)+1
        deg[l["object"]]=deg.get(l["object"],0)+1
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Microsoft YaHei, PingFang SC, sans-serif">']
    parts.append(f'<rect width="{W}" height="{H}" fill="#fbfcfd"/>')
    parts.append(f'<text x="40" y="48" font-size="24" font-weight="bold" fill="#1a1d20">{esc(title)}</text>')
    parts.append(f'<text x="40" y="76" font-size="13" fill="#6c757d">{esc(subtitle)}</text>')
    parts.append(f'<text x="{W-40}" y="48" font-size="12" fill="#adb5bd" text-anchor="end">World Modern Design Movements · {len(nodes)} nodes / {len(links)} edges</text>')
    for l in links:
        a,b = pos[l["subject"]],pos[l["object"]]
        dash = ' stroke-dasharray="5,4"' if l["relation"] in ("批评/回应","传播/转移") else ''
        is_cross = l.get("cross_topic",False)
        color = "#c92a2a" if is_cross else "#9aa5b1"
        width = 1.8 if is_cross else 0.8+l["confidence"]
        parts.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{color}" stroke-width="{width}" stroke-opacity="{0.8 if is_cross else 0.55}"{dash}/>')
        mx,my = (a[0]+b[0])/2,(a[1]+b[1])/2
        parts.append(f'<text x="{mx:.1f}" y="{my-4:.1f}" font-size="9" fill="#868e96" text-anchor="middle">{esc(l["relation"])}</text>')
    for nid in nodes:
        x,y = pos[nid]
        e = E[nid]
        r = 9+min(deg[nid],8)*1.4
        c = COLORS[e["type"]]
        stroke = "#c92a2a" if (nid in E1 and cross) else "#fff"
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" stroke="{stroke}" stroke-width="2.5"/>')
        parts.append(f'<text x="{x:.1f}" y="{y+r+16:.1f}" font-size="12" fill="#212529" text-anchor="middle" font-weight="500">{esc(e["name_zh"])}</text>')
    lx,ly = 40,H-40
    parts.append(f'<text x="{lx}" y="{ly}" font-size="11" fill="#6c757d">图例：</text>')
    for i,(t,cn) in enumerate(TYPE_CN.items()):
        x = lx+60+i*150
        parts.append(f'<circle cx="{x}" cy="{ly-4}" r="6" fill="{COLORS[t]}"/>')
        parts.append(f'<text x="{x+12}" y="{ly}" font-size="11" fill="#495057">{cn}</text>')
    if cross:
        parts.append(f'<line x1="{W-320}" y1="{ly-4}" x2="{W-300}" y2="{ly-4}" stroke="#c92a2a" stroke-width="2"/>')
        parts.append(f'<text x="{W-292}" y="{ly}" font-size="11" fill="#c92a2a">跨专题关联</text>')
    parts.append('</svg>')
    path = os.path.join(OUT,filename)
    with open(path,"w",encoding="utf-8") as f: f.write("\n".join(parts))
    print(f"{filename}: {len(nodes)} nodes, {len(links)} edges -> {path}")

# 图4：风格派—构成主义—纯粹主义对照网络
svg_output(
  "图4 风格派—构成主义—纯粹主义对照子图",
  "展示第二专题三大平行流派的人物、概念、作品与理论文献互动",
  ["WP014","WP015","WP016","WP019","WP020","WP021","WP025","WP026","WP027","WP028","WP029",
   "WC007","WC008","WC009","WC010","WC011","WC012","WC013","WC026",
   "WA001","WA002","WA004","WA005","WA006","WA008","WA009","WA020","WA021",
   "WD007","WD008","WD009","WD010","WD011","WD012","WD013","WD014","WD015",
   "WM007","WM008","WM009","WM010","WM011"],
  lambda l: l["relation"] in ("师承/影响","提出/阐释","演变/转化","创作/设计","著录/引证"),
  "fig4_parallel_movements.svg", seed=11
)

# 图5：流派演变链（从工艺美术到后现代）
svg_output(
  "图5 流派演变与批评回应链",
  "展示从工艺美术运动、新艺术到国际主义、波普、孟菲斯、后现代的演变与批评（虚线=批评）",
  ["WC001","WC002","WC003","WC005","WC007","WC008","WC009","WC010","WC012","WC013","WC014","WC016","WC019","WC020","WC021","WC022","WC023","WC025",
   "WM001","WM002","WM003","WM004","WM005","WM006","WM007","WM008","WM009","WM011","WM012","WM013","WM016","WM017","WM018","WM019",
   "WP001","WP011","WP013","WP030","WP031","WP032","WP035","WP037","WP044","WP045"],
  lambda l: l["relation"] in ("演变/转化","批评/回应"),
  "fig5_evolution_chain.svg", seed=23
)

# 图6：跨专题关联子图（红边=跨专题，红框节点=包豪斯专题实体）
svg_output(
  "图6 跨专题关联子图：世界流派 ↔ 包豪斯",
  "红边为跨专题关系，红框节点属于包豪斯专题；揭示制造联盟、风格派、构成主义与包豪斯的结构耦合",
  ["WP011","WP012","WP013","WP014","WP015","WP019","WP026","WP027","WP031","WP044","WP037",
   "WM006","WM007","WM009","WM018","WC028","WC009","WC022",
   "M001","M002","M008","C009","C028","P036"],
  lambda l: (l.get("cross_topic",False) or l["relation"] in ("传播/转移","演变/转化")),
  "fig6_cross_topic.svg", seed=41, cross=True
)
