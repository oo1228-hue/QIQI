# -*- coding: utf-8 -*-
"""生成三张高分辨率局部知识图谱 SVG（纯 Python 标准库，无第三方依赖）"""
import json, math, os, random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(BASE, "screenshots")

with open(os.path.join(DATA,"entities.json"),encoding="utf-8") as f: E = {e["id"]:e for e in json.load(f)["entities"]}
with open(os.path.join(DATA,"relations.json"),encoding="utf-8") as f: R = json.load(f)["relations"]

COLORS = {"person":"#4c78a8","artifact":"#f58518","concept":"#54a24b",
          "document":"#b279a2","movement":"#e45756","event":"#72b7b2"}
TYPE_CN = {"person":"人物","artifact":"作品","concept":"概念","document":"文献","movement":"流派/制度","event":"事件"}

def layout(nodes, links, seed=42, W=1400, H=900):
    """简单力导向 + 圆初始化的布局"""
    random.seed(seed)
    n = len(nodes)
    pos = {}
    for i, nid in enumerate(nodes):
        a = 2*math.pi*i/n - math.pi/2
        pos[nid] = [W/2 + math.cos(a)*min(W,H)*0.32, H/2 + math.sin(a)*min(W,H)*0.32]
    adj = {i:[] for i in nodes}
    for l in links:
        if l["subject"] in pos and l["object"] in pos:
            adj[l["subject"]].append(l["object"])
            adj[l["object"]].append(l["subject"])
    for it in range(300):
        disp = {i:[0.0,0.0] for i in nodes}
        # 斥力
        for i in range(n):
            for j in range(i+1,n):
                a,b = nodes[i],nodes[j]
                dx,dy = pos[a][0]-pos[b][0], pos[a][1]-pos[b][1]
                d2 = max(dx*dx+dy*dy, 50)
                d = math.sqrt(d2)
                f = 6000/d2
                disp[a][0]+=dx/d*f; disp[a][1]+=dy/d*f
                disp[b][0]-=dx/d*f; disp[b][1]-=dy/d*f
        # 引力
        for l in links:
            a,b = l["subject"],l["object"]
            if a not in pos or b not in pos: continue
            dx,dy = pos[b][0]-pos[a][0], pos[b][1]-pos[a][1]
            d = max(math.sqrt(dx*dx+dy*dy),1)
            f = (d-160)*0.02
            disp[a][0]+=dx/d*f; disp[a][1]+=dy/d*f
            disp[b][0]-=dx/d*f; disp[b][1]-=dy/d*f
        # 向心
        for nid in nodes:
            disp[nid][0] += (W/2-pos[nid][0])*0.008
            disp[nid][1] += (H/2-pos[nid][1])*0.008
        step = 30*(1-it/300)+2
        for nid in nodes:
            m = max(abs(disp[nid][0]),abs(disp[nid][1]),1)
            pos[nid][0] += disp[nid][0]/m*step
            pos[nid][1] += disp[nid][1]/m*step
            pos[nid][0] = max(90,min(W-90,pos[nid][0]))
            pos[nid][1] = max(75,min(H-75,pos[nid][1]))
    return pos

def esc(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def svg_output(title, subtitle, node_ids, rel_filter, filename, seed=42):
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
    parts.append(f'<text x="{W-40}" y="48" font-size="12" fill="#adb5bd" text-anchor="end">Bauhaus Knowledge Graph · {len(nodes)} nodes / {len(links)} edges</text>')
    # 连线
    for l in links:
        a,b = pos[l["subject"]],pos[l["object"]]
        dash = ' stroke-dasharray="5,4"' if l["relation"] in ("批评/回应","传播/转移") else ''
        parts.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#9aa5b1" stroke-width="{0.8+l["confidence"]}" stroke-opacity="0.55"{dash}/>')
        mx,my = (a[0]+b[0])/2,(a[1]+b[1])/2
        parts.append(f'<text x="{mx:.1f}" y="{my-4:.1f}" font-size="9" fill="#868e96" text-anchor="middle">{esc(l["relation"])}</text>')
    # 节点
    for nid in nodes:
        x,y = pos[nid]
        e = E[nid]
        r = 9+min(deg[nid],8)*1.4
        c = COLORS[e["type"]]
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" stroke="#fff" stroke-width="2.5"/>')
        parts.append(f'<text x="{x:.1f}" y="{y+r+16:.1f}" font-size="12" fill="#212529" text-anchor="middle" font-weight="500">{esc(e["name_zh"])}</text>')
    # 图例
    lx,ly = 40,H-40
    parts.append(f'<text x="{lx}" y="{ly}" font-size="11" fill="#6c757d">图例：</text>')
    for i,(t,cn) in enumerate(TYPE_CN.items()):
        x = lx+60+i*150
        parts.append(f'<circle cx="{x}" cy="{ly-4}" r="6" fill="{COLORS[t]}"/>')
        parts.append(f'<text x="{x+12}" y="{ly}" font-size="11" fill="#495057">{cn}</text>')
    parts.append('</svg>')
    path = os.path.join(OUT,filename)
    with open(path,"w",encoding="utf-8") as f: f.write("\n".join(parts))
    print(f"{filename}: {len(nodes)} nodes, {len(links)} edges -> {path}")

# 图1：核心师承与影响网络
svg_output(
  "图1 核心人物师承与影响子图",
  "展示包豪斯—乌尔姆—美国设计教育之间的师承/影响链（实线=师承影响，虚线=批评回应）",
  ["P001","P002","P003","P004","P005","P007","P008","P010","P014","P020","P021","P022","P029","P035"],
  lambda l: l["relation"] in ("师承/影响","批评/回应"),
  "fig1_mentorship.svg", seed=7
)

# 图2：概念演变与跨文本互文
svg_output(
  "图2 概念演变与跨文本互文子图",
  "展示从表现主义、总体艺术到功能主义、系统思维的跨时期概念流变及文献引证",
  ["C001","C002","C003","C004","C005","C006","C010","C011","C012","C015","C016","C019","C021","C022","C023","C026","C028","D001","D007","D008","D009","D010","D011","D013","P001","P005","P008","P021"],
  lambda l: l["relation"] in ("演变/转化","提出/阐释","著录/引证"),
  "fig2_concept_evolution.svg", seed=19
)

# 图3：制度传播与人才迁移
svg_output(
  "图3 制度传播与人才迁移子图",
  "展示包豪斯（M001）→美国哈佛/黑山/IIT→乌尔姆的制度传播与关键人物迁移",
  ["M001","M002","M003","M004","M005","M006","M011","M015","M016","V001","V003","V007","V009","V010","V011","V012","V014","P001","P002","P005","P010","P020","P023"],
  lambda l: l["relation"] in ("传播/转移","演变/转化","成员/参与"),
  "fig3_institutional_transfer.svg", seed=33
)
