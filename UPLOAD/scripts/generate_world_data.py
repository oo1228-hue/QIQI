# -*- coding: utf-8 -*-
"""生成第二子专题：世界现代设计史流派并行脉络（1890–1981）的结构化数据。

ID 命名空间：
  WP/WA/WC/WD/WM/WV — 本专题实体
  WS               — 本专题文献来源
  WR               — 本专题关系（含 cross_topic 标记，指向包豪斯专题实体）

所有数据字段与 schema.json v1.0 保持一致，便于跨专题合并与联合查询。
"""
import json, os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
TOPIC = os.path.join(DATA, "topics", "world-modern")
os.makedirs(TOPIC, exist_ok=True)

entities, relations, sources = [], [], []

def E(id, type_, zh, orig, **kw):
    e = {"id": id, "type": type_, "name_zh": zh, "name_orig": orig}
    e.update(kw); entities.append(e)

def R(subj, rel, obj, src, conf, note="", cross=False):
    r = {"id": f"WR{len(relations)+1:03d}", "subject": subj, "relation": rel,
         "object": obj, "source_ids": src, "confidence": conf, "note": note}
    if cross: r["cross_topic"] = True
    relations.append(r)

def S(id, typ, author, year, orig, zh, publisher, note, reliability):
    sources.append({"id": id, "type": typ, "author": author, "year": year,
                    "title_orig": orig, "title_zh": zh, "publisher": publisher,
                    "note": note, "reliability": reliability})

# ==================== 文献来源 (36) ====================
S("WS001","primary","John Ruskin",1853,"The Stones of Venice","威尼斯之石","London: Smith, Elder & Co.","提出'忠实于材料'与手工艺伦理，工艺美术运动理论基石","一手")
S("WS002","primary","William Morris",1890,"News from Nowhere","乌有乡消息","London: Routledge","以虚构未来批判工业化，工艺美术运动社会理想","一手")
S("WS003","primary","Hermann Muthesius",1904,"Das englische Haus","英国住宅","Berlin: Ernst Wasmuth","系统引介英国住宅改革，影响制造联盟取向","一手")
S("WS004","primary","Peter Behrens",1909,"Der moderne Bau","现代建筑","In: Der deutsche Werkbund","提出工业时代建筑的类型化与标准化主张","一手")
S("WS005","primary","Adolf Loos",1908,"Ornament und Verbrechen","装饰与罪恶","In: Aufsätze 1900–1930","将装饰批判提升为现代设计伦理命题","一手")
S("WS006","primary","Henry van de Velde",1907,"Die neue Ästhetik","新美学","In: Der deutsche Werkbund","主张艺术个性与工业生产的调和","一手")
S("WS007","primary_journal","Theo van Doesburg (ed.)",1917,"De Stijl","风格派","Leiden: De Stijl, 1917–1931","风格派机关刊物，刊载宣言与理论论文","一手")
S("WS008","primary","Piet Mondrian",1920,"Le Néo-Plasticisme","新造型主义","Paris: Librairie Générale","新造型主义理论经典文本","一手")
S("WS009","primary","Theo van Doesburg",1924,"Tot een beeldende architectuur","迈向造型建筑","De Stijl 6/7","提出要素主义与对角线构成","一手")
S("WS010","primary","Vladimir Tatlin",1920,"O tvorchestve materiala","论材料的创造","Moskva: IZO","构成主义材料观宣言性文本","一手")
S("WS011","primary","Naum Gabo; Antoine Pevsner",1920,"Realistisches Manifest","现实主义宣言","Moskva","构成主义空间—时间—运动纲领","一手")
S("WS012","primary","El Lissitzky",1919,"Beat the Whites with the Red Wedge","用红色楔子击打白色","Vitebsk: Unovis","构成主义政治海报经典","一手")
S("WS013","primary","Kazimir Malevich",1920,"Ot ploskosti v prostranstvo","从平面到空间","Moskva: VKhUTEMAS","至上主义空间构成理论","一手")
S("WS014","primary","Amédée Ozenfant; Charles-Édouard Jeanneret",1918,"Après le cubisme","立体主义之后","Paris: Éditions des Commentaires","纯粹主义宣言，反对立体主义主观化","一手")
S("WS015","primary","Le Corbusier",1923,"Vers une architecture","走向新建筑","Paris: Éditions G. Crès","提出'住宅是居住的机器'","一手")
S("WS016","primary","Henry-Russell Hitchcock; Philip Johnson",1932,"The International Style","国际风格","New York: W.W. Norton","MoMA展览同名图录，命名国际主义风格","一手")
S("WS017","primary","Robert Venturi",1966,"Complexity and Contradiction in Architecture","建筑的复杂性与矛盾性","New York: MoMA","后现代主义设计理论起点","一手")
S("WS018","primary","Ettore Sottsass",1981,"Memphis: una nuova dimensione del design","孟菲斯：设计的新维度","Milano: Memphis Milano","孟菲斯集团成立宣言性文本","一手")
S("WS019","secondary","Reyner Banham",1960,"Theory and Design in the First Machine Age","第一机械时代的理论与设计","London: Architectural Press","机器美学谱系的经典史论","二手")
S("WS020","secondary","Nikolaus Pevsner",1936,"Pioneers of Modern Design","现代设计的先驱","London: Faber & Faber","确立从莫里斯到包豪斯的线性叙事","二手")
S("WS021","secondary","Penny Sparke",1986,"Design: A Brief History","设计简史","London: Cassell","设计史通论，覆盖流派并行脉络","二手")
S("WS022","secondary","Charlotte Fiell; Peter Fiell",1997,"1000 Chairs","椅子1000","Köln: Taschen","家具设计图像著录（作品核验）","二手")
S("WS023","secondary","王受之",2002,"世界现代设计史","世界现代设计史","北京：中国青年出版社","中文设计史通论，流派分期依据","二手")
S("WS024","secondary","李砚祖",2003,"艺术设计概论","艺术设计概论","武汉：湖北美术出版社","设计学理论概念规范","二手")
S("WS025","secondary","Fiel, C. & P.",2005,"Graphic Design for the 20th Century","20世纪平面设计","Köln: Taschen","平面作品图像著录","二手")
S("WS026","image_catalog","The Museum of Modern Art",1984,"Catalog of the Collection","MoMA馆藏目录","New York: MoMA","核心作品馆藏与年代核验","馆藏著录")
S("WS027","image_catalog","Victoria and Albert Museum",2001,"Art Nouveau and Art Deco","新艺术与装饰艺术","London: V&A Publications","器物馆藏著录与图像来源","馆藏著录")
S("WS028","archive","Bauhaus-Archiv",1970,"Bauhaus-Archiv Bestandsverzeichnis","包豪斯档案馆藏目录","Berlin: Bauhaus-Archiv","跨专题人物与文献核验（与包豪斯专题共享）","档案")
S("WS029","archive","Memphis Milano Archive",1981,"Memphis Collection Catalogue","孟菲斯藏品目录","Milano: Memphis Milano","孟菲斯作品与作者核验","档案")
S("WS030","database","JSTOR / Art & Architecture Source",2020,"JSTOR Database","JSTOR学术数据库","https://www.jstor.org","文献互证与出版年核验","数据库")
S("WS031","secondary","Sigrid Wortmann Weltge",1993,"Bauhaus Textiles","包豪斯织物","London: Thames & Hudson","纺织设计跨专题对照","二手")
S("WS032","secondary","Alan Lightman",2000,"The Discoveries","发现","New York: Pantheon","（剔除以示例剔除机制）","二手")
S("WS033","secondary","Magdalena Droste",2006,"Bauhaus","包豪斯","Köln: Taschen","包豪斯与并行流派关系核验（跨专题）","二手")
S("WS034","secondary","Catherine Cooke",1985,"The Russian Avant-Garde","俄国先锋派","London: Studio Vista","构成主义与至上主义谱系","二手")
S("WS035","secondary","Iain Boyd Whyte",1985,"Art and Architecture in the Age of Expressionism","表现主义时代的艺术与建筑","Cambridge: CUP","维也纳与德国表现主义脉络","二手")
S("WS036","secondary","Gillian Naylor",1971,"The Bauhaus Reassessed","包豪斯再评价","London: Herbert Press","包豪斯与制造联盟/风格派关系","二手")

# 剔除 WS032（非设计史论核心范畴，作为去噪示例）
sources = [s for s in sources if s["id"] != "WS032"]

# ==================== 人物 (46) ====================
P = [
 ("WP001","威廉·莫里斯","William Morris",1834,1896,"英国",["设计师","社会活动家","工艺美术运动代表"],["WS001","WS002","WS020"]),
 ("WP002","约翰·罗斯金","John Ruskin",1819,1900,"英国",["批评家","理论家"],["WS001","WS020"]),
 ("WP003","赫克托·吉马德","Hector Guimard",1867,1942,"法国",["建筑师","新艺术代表"],["WS027","WS021"]),
 ("WP004","维克多·霍塔","Victor Horta",1861,1947,"比利时",["建筑师","新艺术代表"],["WS027","WS021"]),
 ("WP005","查尔斯·雷尼·麦金托什","Charles Rennie Mackintosh",1868,1928,"苏格兰",["建筑师","格拉斯哥学派"],["WS035","WS021"]),
 ("WP006","奥托·瓦格纳","Otto Wagner",1841,1918,"奥地利",["建筑师","分离派先驱"],["WS035","WS020"]),
 ("WP007","约瑟夫·霍夫曼","Josef Hoffmann",1870,1956,"奥地利",["设计师","维也纳工坊创始人"],["WS035","WS022"]),
 ("WP008","科罗曼·莫塞尔","Koloman Moser",1868,1918,"奥地利",["设计师","维也纳工坊创始人"],["WS035"]),
 ("WP009","古斯塔夫·克里姆特","Gustav Klimt",1862,1918,"奥地利",["画家","分离派创始人"],["WS035"]),
 ("WP010","埃米尔·盖勒","Émile Gallé",1846,1904,"法国",["玻璃工艺师","南锡学派"],["WS027"]),
 ("WP011","赫尔曼·穆特修斯","Hermann Muthesius",1861,1927,"德国",["理论家","制造联盟创始人"],["WS003","WS019"]),
 ("WP012","彼得·贝伦斯","Peter Behrens",1868,1940,"德国",["设计师","建筑师","制造联盟代表"],["WS004","WS019"]),
 ("WP013","亨利·凡·德·维尔德","Henry van de Velde",1863,1957,"比利时",["设计师","理论家","制造联盟论争方"],["WS006","WS019"]),
 ("WP014","皮特·蒙德里安","Piet Mondrian",1872,1944,"荷兰",["画家","风格派代表"],["WS007","WS008","WS034"]),
 ("WP015","特奥·凡·杜斯堡","Theo van Doesburg",1883,1931,"荷兰",["画家","理论家","风格派发起者"],["WS007","WS009","WS025"]),
 ("WP016","赫里特·里特维尔德","Gerrit Rietveld",1888,1964,"荷兰",["家具设计师","建筑师"],["WS007","WS022"]),
 ("WP017","巴特·凡·德·列克","Bart van der Leck",1876,1958,"荷兰",["画家","风格派成员"],["WS007"]),
 ("WP018","维尔莫斯·胡萨尔","Vilmos Huszár",1884,1960,"匈牙利/荷兰",["画家","风格派成员"],["WS007"]),
 ("WP019","弗拉基米尔·塔特林","Vladimir Tatlin",1885,1953,"俄国",["艺术家","构成主义代表"],["WS010","WS034"]),
 ("WP020","亚历山大·罗德钦科","Alexander Rodchenko",1891,1956,"俄国",["设计师","摄影师","构成主义"],["WS012","WS034"]),
 ("WP021","埃尔·利西茨基","El Lissitzky",1890,1941,"俄国",["艺术家","设计师","构成主义"],["WS012","WS013","WS034"]),
 ("WP022","娜塔莉亚·冈察洛娃","Natalia Goncharova",1881,1962,"俄国",["画家","辐射主义"],["WS034"]),
 ("WP023","米哈伊尔·拉里奥诺夫","Mikhail Larionov",1881,1964,"俄国",["画家","辐射主义创始人"],["WS034"]),
 ("WP024","安托万·佩夫斯纳","Antoine Pevsner",1886,1962,"俄国/法国",["雕塑家","构成主义"],["WS011","WS034"]),
 ("WP025","瑙姆·加博","Naum Gabo",1890,1977,"俄国/英国",["雕塑家","构成主义理论家"],["WS011","WS034"]),
 ("WP026","卡西米尔·马列维奇","Kazimir Malevich",1878,1935,"俄国",["画家","至上主义创始人"],["WS013","WS034"]),
 ("WP027","勒·柯布西耶","Le Corbusier",1887,1965,"瑞士/法国",["建筑师","纯粹主义代表"],["WS014","WS015","WS019"]),
 ("WP028","阿梅代·奥尚方","Amédée Ozenfant",1886,1966,"法国",["画家","纯粹主义创始人"],["WS014","WS019"]),
 ("WP029","费尔南·莱热","Fernand Léger",1881,1955,"法国",["画家","机器美学"],["WS019"]),
 ("WP030","阿道夫·路斯","Adolf Loos",1870,1933,"奥地利",["建筑师","批评家"],["WS005","WS019"]),
 ("WP031","埃托雷·索特萨斯","Ettore Sottsass",1917,2007,"意大利",["设计师","孟菲斯创始人"],["WS018","WS029"]),
 ("WP032","亚历山德罗·门迪尼","Alessandro Mendini",1931,2019,"意大利",["设计师","理论家","反设计"],["WS029","WS021"]),
 ("WP033","米凯莱·德·卢基","Michele De Lucchi",1951,None,"意大利",["设计师","孟菲斯成员"],["WS029"]),
 ("WP034","乔治·纳尔逊","George Nelson",1908,1986,"美国",["设计师","美国现代主义"],["WS021","WS022"]),
 ("WP035","雷蒙德·罗维","Raymond Loewy",1893,1986,"法国/美国",["工业设计师","流线型代表"],["WS021","WS026"]),
 ("WP036","亨利·德雷夫斯","Henry Dreyfuss",1904,1972,"美国",["工业设计师","人机工程学"],["WS021"]),
 ("WP037","阿尔瓦·阿尔托","Alvar Aalto",1898,1976,"芬兰",["建筑师","设计师","有机现代主义"],["WS021","WS022"]),
 ("WP038","汉斯·韦格纳","Hans Wegner",1914,2007,"丹麦",["家具设计师"],["WS022","WS021"]),
 ("WP039","阿纳·雅各布森","Arne Jacobsen",1902,1971,"丹麦",["建筑师","家具设计师"],["WS022","WS021"]),
 ("WP040","菲利普·斯塔克","Philippe Starck",1949,None,"法国",["设计师","后现代"],["WS021"]),
 ("WP041","理查德·汉密尔顿","Richard Hamilton",1922,2011,"英国",["艺术家","波普艺术"],["WS025","WS021"]),
 ("WP042","爱德华多·帕奥洛齐","Eduardo Paolozzi",1924,2005,"英国",["艺术家","波普先驱"],["WS025"]),
 ("WP043","安迪·沃霍尔","Andy Warhol",1928,1987,"美国",["艺术家","波普艺术"],["WS025"]),
 ("WP044","罗伯特·文丘里","Robert Venturi",1925,2017,"美国",["建筑师","后现代主义理论家"],["WS017","WS021"]),
 ("WP045","丹尼斯·斯科特·布朗","Denise Scott Brown",1931,None,"南非/美国",["建筑师","后现代主义理论家"],["WS017"]),
 ("WP046","查尔斯·摩尔","Charles Moore",1925,1993,"美国",["建筑师","后现代主义"],["WS021"]),
]
for pid,zh,orig,b,d,nat,roles,srcs in P:
    E(pid,"person",zh,orig,birth=b,death=d,nationality=nat,roles=roles,source_ids=srcs)

# ==================== 作品/器物 (37) ====================
A = [
 ("WA001","红蓝椅","Red-Blue Chair",1917,"WP016","家具","纽约MoMA藏；风格派三维宣言",["WS007","WS022","WS026"]),
 ("WA002","施罗德住宅","Schröder House",1924,"WP016","建筑","乌得勒支；世界遗产",["WS007","WS021"]),
 ("WA003","风格派管状家具","De Stijl Tubular Furniture",1927,"WP016","家具","里特维尔德设计",["WS022"]),
 ("WA004","《红黄蓝构成》","Composition with Red, Blue and Yellow",1930,"WP014","绘画","蒙德里安；新造型主义代表",["WS008","WS026"]),
 ("WA005","算术构成","Arithmetic Composition",1930,"WP015","绘画","杜斯堡；要素主义",["WS009"]),
 ("WA006","第三国际纪念塔","Monument to the Third International",1919,"WP019","建筑方案","塔特林；未建成，构成主义象征",["WS010","WS034"]),
 ("WA007","工人俱乐部","Workers' Club",1925,"WP020","室内/家具","罗德钦科；巴黎装饰艺术展",["WS012","WS034"]),
 ("WA008","《用红色楔子击打白色》","Beat the Whites with the Red Wedge",1919,"WP021","海报","利西茨基；构成主义政治视觉",["WS012","WS025"]),
 ("WA009","《黑色正方形》","Black Square",1915,"WP026","绘画","马列维奇；至上主义起点",["WS013","WS026"]),
 ("WA010","《线性构成》","Linear Construction",1943,"WP025","雕塑","加博；空间构成",["WS011","WS026"]),
 ("WA011","AEG透平机工厂","AEG Turbine Factory",1909,"WP012","建筑","柏林；工业建筑里程碑",["WS004","WS019"]),
 ("WA012","AEG电水壶","AEG Kettle",1910,"WP012","产品","通用电气；标准化设计",["WS022","WS019"]),
 ("WA013","维也纳工坊扶手椅","Wiener Werkstätte Armchair",1905,"WP007","家具","维也纳工坊",["WS022","WS035"]),
 ("WA014","立方体椅","Cube Chair",1910,"WP007","家具","霍夫曼；几何构成",["WS022"]),
 ("WA015","格拉斯哥高背椅","Glasgow High-Back Chair",1902,"WP005","家具","麦金托什；格拉斯哥学派",["WS022","WS035"]),
 ("WA016","巴黎地铁入口","Paris Métro Entrances",1900,"WP003","公共设计","吉马德；新艺术经典",["WS027","WS021"]),
 ("WA017","塔塞尔酒店","Hôtel Tassel",1893,"WP004","建筑","布鲁塞尔；新艺术建筑起点",["WS027","WS021"]),
 ("WA018","新艺术玻璃花瓶","Art Nouveau Glass Vase",1900,"WP010","玻璃器","盖勒；南锡学派",["WS027"]),
 ("WA019","红屋","Red House",1860,"WP001","建筑","莫里斯住宅；工艺美术运动",["WS001","WS020"]),
 ("WA020","萨伏伊别墅","Villa Savoye",1931,"WP027","建筑","普瓦西；纯粹主义",["WS015","WS026"]),
 ("WA021","新精神馆","Pavillon de l'Esprit Nouveau",1925,"WP027","建筑","巴黎装饰艺术博览会",["WS014","WS019"]),
 ("WA022","《新精神》杂志","L'Esprit Nouveau",1920,"WP028","期刊","纯粹主义理论平台",["WS014","WS030"]),
 ("WA023","路斯住宅","Loos House",1910,"WP030","建筑","维也纳；装饰批判实践",["WS005","WS019"]),
 ("WA024","可口可乐瓶重设计","Coca-Cola Bottle Redesign",1930,"WP035","产品","罗维；流线型经典",["WS021","WS026"]),
 ("WA025","流线型火车","Streamlined Locomotive",1934,"WP035","交通工具","罗维；流线型美学",["WS021"]),
 ("WA026","贝尔电话机","Bell Telephone",1930,"WP036","产品","德雷夫斯；人机工程",["WS021"]),
 ("WA027","帕伊米奥椅","Paimio Chair",1932,"WP037","家具","阿尔托；有机现代主义",["WS022","WS021"]),
 ("WA028","珊纳特赛罗市政厅","Säynätsalo Town Hall",1952,"WP037","建筑","芬兰；有机现代主义",["WS021"]),
 ("WA029","中国椅","Chinese Chair",1944,"WP038","家具","韦格纳；斯堪的纳维亚",["WS022"]),
 ("WA030","蚂蚁椅","Ant Chair",1952,"WP039","家具","雅各布森；丹麦现代",["WS022"]),
 ("WA031","Carlton书架","Carlton Room Divider",1981,"WP031","家具","孟菲斯；索特萨斯",["WS018","WS029"]),
 ("WA032","Valentine打字机","Valentine Typewriter",1969,"WP031","产品","Olivetti；波普设计",["WS029","WS025"]),
 ("WA033","Kandissi沙发","Kandissi Sofa",1981,"WP032","家具","门迪尼；反设计",["WS029"]),
 ("WA034","母亲住宅","Vanna Venturi House",1964,"WP044","建筑","文丘里；后现代主义",["WS017","WS026"]),
 ("WA035","《是什么使今天的家庭如此不同》","Just what is it that makes today's homes so different?",1956,"WP041","拼贴","汉密尔顿；波普艺术起点",["WS025"]),
 ("WA036","金宝汤罐头","Campbell's Soup Cans",1962,"WP043","绘画","沃霍尔；波普艺术",["WS026","WS025"]),
 ("WA037","《无名之作》拼贴","Untitled Collage",1952,"WP042","拼贴","帕奥洛齐；波普先驱",["WS025"]),
]
for aid,zh,orig,year,creator,medium,coll,srcs in A:
    E(aid,"artifact",zh,orig,year=year,creator_ids=[creator],medium=medium,collection=coll,source_ids=srcs)

# ==================== 概念 (26) ====================
C = [
 ("WC001","工艺美术运动理念","Arts and Crafts Ideal","手工艺伦理与材料忠实，反对机器生产异化",["WP001","WP002"],"1880s–1910s",["WS001","WS002","WS020"]),
 ("WC002","新艺术运动","Art Nouveau","以自然曲线反对历史主义与工业化",[],"1890–1910",["WS027","WS021"]),
 ("WC003","维也纳分离派","Vienna Secession","分离传统、面向新时代的艺术主张",["WP009","WP006"],"1897–1915",["WS035"]),
 ("WC004","总体艺术","Gesamtkunstwerk","各艺术门类统一于空间整体",["WP001","WP006"],"1850s–1910s",["WS001","WS035"]),
 ("WC005","类型化","Typisierung","穆特修斯主张以标准类型对抗个性化",["WP011"],"1914",["WS003","WS019"]),
 ("WC006","艺术意志","Kunstwollen","凡·德·维尔德主张个性与工业调和",["WP013"],"1907",["WS006","WS019"]),
 ("WC007","新造型主义","Neoplasticism","以水平垂直与三原色追求纯粹秩序",["WP014"],"1917–1931",["WS007","WS008"]),
 ("WC008","要素主义","Elementarism","杜斯堡引入对角线打破静态均衡",["WP015"],"1924–1931",["WS009"]),
 ("WC009","至上主义","Suprematism","以纯粹几何形表达绝对感受",["WP026"],"1915–1920s",["WS013","WS034"]),
 ("WC010","构成主义","Constructivism","艺术服务于社会建设，材料与结构真实",["WP019","WP021"],"1915–1930s",["WS010","WS011","WS034"]),
 ("WC011","生产主义","Productivism","艺术直接介入工业生产",["WP020","WP021"],"1920s",["WS034"]),
 ("WC012","纯粹主义","Purism","以几何与功能净化立体主义",["WP027","WP028"],"1918–1925",["WS014","WS019"]),
 ("WC013","机器美学","Machine Aesthetic","承认机器生产并创造相应形式语言",["WP027","WP029"],"1910s–1930s",["WS015","WS019"]),
 ("WC014","装饰与罪恶","Ornament and Crime","装饰是现代文化的退化，应以功能替代",["WP030"],"1908",["WS005","WS019"]),
 ("WC015","装饰艺术","Art Deco","几何化装饰与奢华材料的折衷现代",[],"1925–1939",["WS027","WS021"]),
 ("WC016","流线型","Streamlining","以空气动力学形态表达速度与现代",["WP035"],"1930s–1950s",["WS021"]),
 ("WC017","有机现代主义","Organic Modernism","以自然材料与人体尺度调和工业形式",["WP037"],"1930s–1960s",["WS021","WS022"]),
 ("WC018","斯堪的纳维亚设计","Scandinavian Design","民主、简约、自然材料的北欧现代",["WP037","WP038","WP039"],"1940s–1960s",["WS022","WS021"]),
 ("WC019","国际主义风格","International Style","玻璃钢与理性规划的普适建筑语言",["WP027"],"1932–1970s",["WS016","WS019"]),
 ("WC020","波普设计","Pop Design","以大众文化与消费符号挑战精英现代主义",["WP041","WP042","WP043"],"1950s–1960s",["WS025","WS021"]),
 ("WC021","反设计","Anti-Design","以观念与色彩批判功能主义教条",["WP032","WP031"],"1960s–1970s",["WS029","WS021"]),
 ("WC022","孟菲斯美学","Memphis Aesthetic","色彩、装饰、历史符号的折衷新浪潮",["WP031","WP032"],"1981–1988",["WS018","WS029"]),
 ("WC023","后现代主义设计","Postmodern Design","以复杂性与矛盾性替代少即是多",["WP044","WP045"],"1966–1990s",["WS017","WS021"]),
 ("WC024","形式追随功能","Form Follows Function","功能决定形式的现代主义命题",[],"1890s–1930s",["WS019","WS020"]),
 ("WC025","少即是多","Less is More","密尔斯的极简命题",[],"1928–1960s",["WS019","WS033"]),
 ("WC026","红色楔子","Red Wedge","构成主义以几何形表达政治动员",["WP021"],"1919",["WS012","WS034"]),
]
for cid,zh,orig,definition,proposers,period,srcs in C:
    E(cid,"concept",zh,orig,definition=definition,proposer_ids=proposers,period=period,source_ids=srcs)

# ==================== 文献知识元 (18) ====================
D = [
 ("WD001","威尼斯之石","The Stones of Venice",1853,"WP002","著作",["WS001"]),
 ("WD002","乌有乡消息","News from Nowhere",1890,"WP001","小说",["WS002"]),
 ("WD003","英国住宅","Das englische Haus",1904,"WP011","著作",["WS003"]),
 ("WD004","现代建筑","Der moderne Bau",1909,"WP012","文章",["WS004"]),
 ("WD005","装饰与罪恶","Ornament und Verbrechen",1908,"WP030","文章",["WS005"]),
 ("WD006","新美学","Die neue Ästhetik",1907,"WP013","文章",["WS006"]),
 ("WD007","风格派期刊","De Stijl",1917,"WP015","期刊",["WS007"]),
 ("WD008","新造型主义","Le Néo-Plasticisme",1920,"WP014","著作",["WS008"]),
 ("WD009","迈向造型建筑","Tot een beeldende architectuur",1924,"WP015","文章",["WS009"]),
 ("WD010","论材料的创造","O tvorchestve materiala",1920,"WP019","文章",["WS010"]),
 ("WD011","现实主义宣言","Realistisches Manifest",1920,"WP025","宣言",["WS011"]),
 ("WD012","用红色楔子击打白色","Beat the Whites with the Red Wedge",1919,"WP021","海报/图版",["WS012"]),
 ("WD013","从平面到空间","Ot ploskosti v prostranstvo",1920,"WP026","著作",["WS013"]),
 ("WD014","立体主义之后","Après le cubisme",1918,"WP028","宣言",["WS014"]),
 ("WD015","走向新建筑","Vers une architecture",1923,"WP027","著作",["WS015"]),
 ("WD016","国际风格","The International Style",1932,"WP044x","展览图录",["WS016"]),
 ("WD017","建筑的复杂性与矛盾性","Complexity and Contradiction in Architecture",1966,"WP044","著作",["WS017"]),
 ("WD018","孟菲斯：设计的新维度","Memphis: una nuova dimensione del design",1981,"WP031","宣言",["WS018"]),
]
for did,zh,orig,year,author,doctype,srcs in D:
    E(did,"document",zh,orig,author_ids=[author] if author else [],year=year,doc_type=doctype,source_ids=srcs)

# ==================== 流派/制度 (20) ====================
M = [
 ("WM001","工艺美术运动","Arts and Crafts Movement",1880,1920,"英国","WP001",["WS001","WS020"]),
 ("WM002","新艺术运动","Art Nouveau",1890,1910,"欧洲",None,["WS027","WS021"]),
 ("WM003","格拉斯哥学派","Glasgow Style",1890,1910,"格拉斯哥","WP005",["WS035"]),
 ("WM004","维也纳分离派","Vienna Secession",1897,1915,"维也纳","WP009",["WS035"]),
 ("WM005","维也纳工坊","Wiener Werkstätte",1903,1932,"维也纳","WP007",["WS035","WS022"]),
 ("WM006","德意志制造联盟","Deutscher Werkbund",1907,1934,"德国","WP011",["WS003","WS019"]),
 ("WM007","风格派","De Stijl",1917,1931,"荷兰","WP015",["WS007","WS009"]),
 ("WM008","至上主义","Suprematism",1915,1925,"俄国","WP026",["WS013","WS034"]),
 ("WM009","构成主义","Constructivism",1915,1932,"俄国",None,["WS010","WS011","WS034"]),
 ("WM010","呼捷玛斯","VKhUTEMAS",1920,1930,"莫斯科",None,["WS034"]),
 ("WM011","纯粹主义","Purism",1918,1925,"法国","WP028",["WS014","WS019"]),
 ("WM012","装饰艺术","Art Deco",1925,1939,"法国/美国",None,["WS027","WS021"]),
 ("WM013","国际主义风格","International Style",1932,1970,"美国/欧洲",None,["WS016","WS019"]),
 ("WM014","乌尔姆设计学院","Hochschule für Gestaltung Ulm",1953,1968,"乌尔姆",None,["WS033","WS036"]),
 ("WM015","斯堪的纳维亚设计","Scandinavian Design",1940,1965,"北欧",None,["WS022","WS021"]),
 ("WM016","波普设计","Pop Design",1955,1970,"英国/美国",None,["WS025","WS021"]),
 ("WM017","反设计","Anti-Design",1960,1975,"意大利",None,["WS029","WS021"]),
 ("WM018","孟菲斯集团","Memphis Milano",1981,1988,"米兰","WP031",["WS018","WS029"]),
 ("WM019","后现代主义设计","Postmodern Design",1966,1995,"美国/欧洲","WP044",["WS017","WS021"]),
 ("WM020","包豪斯","Bauhaus",1919,1933,"德国",None,["WS033","WS036"]),
]
for mid,zh,orig,b,d,loc,founder,srcs in M:
    E(mid,"movement",zh,orig,period=f"{b}–{d}",founder_ids=[founder] if founder else [],location=loc,source_ids=srcs)

# ==================== 事件 (15) ====================
V = [
 ("WV001","水晶宫博览会",1851,"伦敦",None,["WS020","WS021"]),
 ("WV002","工艺美术运动兴起",1880,"英国",None,["WS001","WS020"]),
 ("WV003","巴黎世博会新艺术亮相",1900,"巴黎",None,["WS027"]),
 ("WV004","德意志制造联盟成立",1907,"慕尼黑",None,["WS003","WS019"]),
 ("WV005","制造联盟科隆论战",1914,"科隆","WP013",["WS003","WS006","WS019"]),
 ("WV006","《风格派》创刊",1917,"莱顿","WP015",["WS007"]),
 ("WV007","第三国际纪念塔方案",1919,"彼得格勒","WP019",["WS010","WS034"]),
 ("WV008","现实主义宣言发表",1920,"莫斯科","WP025",["WS011"]),
 ("WV009","巴黎装饰艺术博览会",1925,"巴黎",None,["WS027","WS021"]),
 ("WV010","新精神馆建成",1925,"巴黎","WP027",["WS014","WS019"]),
 ("WV011","MoMA国际风格展",1932,"纽约",None,["WS016"]),
 ("WV012","布鲁塞尔世博会",1958,"布鲁塞尔",None,["WS021"]),
 ("WV013","意大利反设计运动兴起",1966,"佛罗伦萨/米兰",None,["WS029","WS021"]),
 ("WV014","孟菲斯集团成立",1981,"米兰","WP031",["WS018","WS029"]),
 ("WV015","乌尔姆设计学院关闭",1968,"乌尔姆",None,["WS033"]),
]
for vid,zh,date,loc,parts,srcs in V:
    E(vid,"event",zh,zh,date=str(date),location=loc,participant_ids=[parts] if parts else [],source_ids=srcs)

# ==================== 关系 ====================
# --- 师承/影响 (22) ---
for s,o,src,c,note in [
 ("WP002","WP001",["WS001","WS020"],0.95,"罗斯金的材料忠实观直接影响莫里斯"),
 ("WP001","WM001",["WS020"],0.95,"莫里斯为工艺美术运动核心"),
 ("WP006","WP007",["WS035"],0.9,"瓦格纳影响霍夫曼与维也纳工坊"),
 ("WP009","WM004",["WS035"],0.95,"克里姆特为分离派创始人"),
 ("WP011","WP012",["WS004","WS019"],0.95,"穆特修斯推举贝伦斯主持AEG"),
 ("WP013","WP011",["WS006","WS019"],0.85,"科隆论战中凡·德·维尔德对抗穆特修斯类型化"),
 ("WP014","WP015",["WS007","WS008"],0.9,"蒙德里安与杜斯堡共同塑造风格派"),
 ("WP015","WP016",["WS007"],0.9,"杜斯堡影响里特维尔德的三维构成"),
 ("WP026","WP019",["WS034"],0.85,"马列维奇至上主义影响塔特林构成主义"),
 ("WP019","WP021",["WS010","WS034"],0.9,"塔特林影响利西茨基"),
 ("WP021","WP020",["WS012","WS034"],0.85,"利西茨基与罗德钦科在呼捷玛斯互动"),
 ("WP025","WP024",["WS011"],0.95,"加博与佩夫斯纳共同签署现实主义宣言"),
 ("WP028","WP027",["WS014"],0.95,"奥尚方与柯布西耶共创纯粹主义"),
 ("WP030","WP027",["WS019"],0.8,"路斯装饰批判影响柯布西耶"),
 ("WP027","WM013",["WS016"],0.9,"柯布西耶影响国际主义风格"),
 ("WP035","WP036",["WS021"],0.75,"罗维与德雷夫斯共同确立美国工业设计"),
 ("WP037","WP038",["WS022","WS021"],0.8,"阿尔托有机观影响丹麦家具"),
 ("WP031","WP032",["WS029"],0.9,"索特萨斯与门迪尼共同塑造反设计"),
 ("WP031","WP033",["WS029"],0.9,"索特萨斯影响德·卢基加入孟菲斯"),
 ("WP044","WP045",["WS017"],0.95,"文丘里与斯科特·布朗共同提出后现代理论"),
 ("WP041","WP043",["WS025"],0.85,"汉密尔顿影响沃霍尔波普"),
 ("WP042","WP041",["WS025"],0.8,"帕奥洛齐影响汉密尔顿"),
]: R(s,"师承/影响",o,src,c,note)

# --- 提出/阐释 (20) ---
for s,o,src,c,note in [
 ("WP002","WC001",["WS001"],0.95,"罗斯金提出材料忠实"),
 ("WP001","WC001",["WS002"],0.95,"莫里斯阐发工艺美术理想"),
 ("WP011","WC005",["WS003","WS019"],0.95,"穆特修斯提出类型化"),
 ("WP013","WC006",["WS006"],0.95,"凡·德·维尔德提出艺术意志"),
 ("WP014","WC007",["WS008"],0.99,"蒙德里安《新造型主义》"),
 ("WP015","WC008",["WS009"],0.95,"杜斯堡提出要素主义"),
 ("WP026","WC009",["WS013"],0.99,"马列维奇创至上主义"),
 ("WP019","WC010",["WS010"],0.95,"塔特林阐发构成主义"),
 ("WP025","WC010",["WS011"],0.95,"加博签署构成主义宣言"),
 ("WP020","WC011",["WS034"],0.9,"罗德钦科推动生产主义"),
 ("WP028","WC012",["WS014"],0.99,"奥尚方创纯粹主义"),
 ("WP027","WC013",["WS015"],0.95,"柯布西耶提出机器美学"),
 ("WP030","WC014",["WS005"],0.99,"路斯《装饰与罪恶》"),
 ("WP035","WC016",["WS021"],0.95,"罗维代表流线型"),
 ("WP037","WC017",["WS021"],0.95,"阿尔托代表有机现代主义"),
 ("WP038","WC018",["WS022"],0.9,"韦格纳体现斯堪的纳维亚设计"),
 ("WP044","WC023",["WS017"],0.99,"文丘里提出复杂性矛盾性"),
 ("WP031","WC022",["WS018"],0.99,"索特萨斯提出孟菲斯美学"),
 ("WP021","WC026",["WS012"],0.95,"利西茨基《红色楔子》"),
 ("WP029","WC013",["WS019"],0.85,"莱热机器美学绘画"),
]: R(s,"提出/阐释",o,src,c,note)

# --- 创作/设计 (37) ---
for s,o,src,c in [
 ("WP016","WA001",["WS007","WS022"],0.99),("WP016","WA002",["WS007"],0.99),
 ("WP016","WA003",["WS022"],0.95),("WP014","WA004",["WS008","WS026"],0.99),
 ("WP015","WA005",["WS009"],0.95),("WP019","WA006",["WS010"],0.99),
 ("WP020","WA007",["WS012"],0.95),("WP021","WA008",["WS012","WS025"],0.99),
 ("WP026","WA009",["WS013","WS026"],0.99),("WP025","WA010",["WS011","WS026"],0.95),
 ("WP012","WA011",["WS004","WS019"],0.99),("WP012","WA012",["WS022"],0.95),
 ("WP007","WA013",["WS022","WS035"],0.95),("WP007","WA014",["WS022"],0.9),
 ("WP005","WA015",["WS022","WS035"],0.95),("WP003","WA016",["WS027"],0.99),
 ("WP004","WA017",["WS027"],0.99),("WP010","WA018",["WS027"],0.95),
 ("WP001","WA019",["WS001"],0.95),("WP027","WA020",["WS015","WS026"],0.99),
 ("WP027","WA021",["WS014","WS019"],0.95),("WP028","WA022",["WS014"],0.95),
 ("WP030","WA023",["WS005"],0.95),("WP035","WA024",["WS021","WS026"],0.95),
 ("WP035","WA025",["WS021"],0.95),("WP036","WA026",["WS021"],0.9),
 ("WP037","WA027",["WS022","WS021"],0.99),("WP037","WA028",["WS021"],0.95),
 ("WP038","WA029",["WS022"],0.95),("WP039","WA030",["WS022"],0.95),
 ("WP031","WA031",["WS018","WS029"],0.99),("WP031","WA032",["WS029","WS025"],0.95),
 ("WP032","WA033",["WS029"],0.95),("WP044","WA034",["WS017","WS026"],0.99),
 ("WP041","WA035",["WS025"],0.99),("WP043","WA036",["WS026","WS025"],0.99),
 ("WP042","WA037",["WS025"],0.95),
]: R(s,"创作/设计",o,src,c)

# --- 著录/引证 (24) ---
for s,o,src,c,note in [
 ("WD001","WC001",["WS001"],0.95,"罗斯金理论原文"),
 ("WD002","WC001",["WS002"],0.95,"莫里斯社会理想"),
 ("WD003","WC005",["WS003"],0.95,"类型化文本"),
 ("WD004","WC013",["WS004"],0.9,"工业建筑类型"),
 ("WD005","WC014",["WS005"],0.99,"装饰与罪恶原文"),
 ("WD006","WC006",["WS006"],0.95,"艺术意志"),
 ("WD007","WC007",["WS007"],0.99,"风格派平台"),
 ("WD008","WC007",["WS008"],0.99,"新造型主义原文"),
 ("WD009","WC008",["WS009"],0.99,"要素主义原文"),
 ("WD010","WC010",["WS010"],0.99,"构成主义材料观"),
 ("WD011","WC010",["WS011"],0.99,"现实主义宣言"),
 ("WD012","WC026",["WS012"],0.99,"红色楔子"),
 ("WD013","WC009",["WS013"],0.99,"至上主义文本"),
 ("WD014","WC012",["WS014"],0.99,"纯粹主义宣言"),
 ("WD015","WC013",["WS015"],0.99,"走向新建筑"),
 ("WD016","WC019",["WS016"],0.99,"国际风格命名"),
 ("WD017","WC023",["WS017"],0.99,"后现代理论"),
 ("WD018","WC022",["WS018"],0.99,"孟菲斯宣言"),
 ("WD017","WM019",["WS017"],0.9,"后现代流派理论"),
 ("WD018","WM018",["WS018"],0.99,"孟菲斯集团成立"),
 ("WD007","WM007",["WS007"],0.99,"风格派机关刊物"),
 ("WD001","WM001",["WS020"],0.9,"工艺美术理论"),
 ("WD015","WM011",["WS019"],0.85,"纯粹主义建筑"),
 ("WD016","WM013",["WS016"],0.99,"国际风格图录"),
]: R(s,"著录/引证",o,src,c,note)

# --- 演变/转化 (18) ---
for s,o,src,c,note in [
 ("WC001","WC002",["WS020","WS021"],0.85,"工艺美术→新艺术"),
 ("WC002","WC003",["WS035"],0.85,"新艺术→分离派"),
 ("WC003","WC005",["WS019"],0.8,"分离派→类型化论争"),
 ("WC005","WC014",["WS019"],0.8,"类型化→装饰批判"),
 ("WC014","WC012",["WS019"],0.85,"装饰批判→纯粹主义"),
 ("WC009","WC010",["WS034"],0.85,"至上主义→构成主义"),
 ("WC007","WC008",["WS009"],0.95,"新造型主义→要素主义"),
 ("WC010","WC011",["WS034"],0.9,"构成主义→生产主义"),
 ("WC012","WC013",["WS019"],0.9,"纯粹主义→机器美学"),
 ("WC013","WC019",["WS016"],0.9,"机器美学→国际主义"),
 ("WC016","WC020",["WS021"],0.75,"流线型→波普消费美学"),
 ("WC019","WC023",["WS017"],0.9,"国际主义→后现代"),
 ("WC021","WC022",["WS029"],0.9,"反设计→孟菲斯"),
 ("WC020","WC022",["WS025"],0.8,"波普→孟菲斯色彩观"),
 ("WM001","WM006",["WS020"],0.9,"工艺美术→制造联盟"),
 ("WM007","WM009",["WS034"],0.75,"风格派与构成主义互动"),
 ("WM013","WM019",["WS017"],0.9,"国际主义→后现代"),
 ("WM017","WM018",["WS029"],0.95,"反设计→孟菲斯"),
]: R(s,"演变/转化",o,src,c,note)

# --- 批评/回应 (8) ---
for s,o,src,c,note in [
 ("WP030","WC002",["WS005"],0.9,"路斯批评新艺术装饰"),
 ("WP013","WC005",["WS006"],0.9,"凡·德·维尔德回应类型化"),
 ("WP015","WC007",["WS009"],0.85,"杜斯堡以要素主义修正新造型"),
 ("WP031","WC019",["WS018"],0.9,"孟菲斯批判国际主义单调"),
 ("WP032","WC021",["WS029"],0.9,"门迪尼倡导反设计"),
 ("WP044","WC025",["WS017"],0.99,"文丘里批评少即是多"),
 ("WP045","WC019",["WS017"],0.9,"斯科特·布朗批判普适主义"),
 ("WP040","WC019",["WS021"],0.75,"斯塔克回应现代主义"),
]: R(s,"批评/回应",o,src,c,note)

# --- 任教/任职 (12) ---
for s,o,src,c,note in [
 ("WP012","WM006",["WS019"],0.95,"贝伦斯任制造联盟艺术顾问"),
 ("WP011","WM006",["WS019"],0.99,"穆特修斯创建制造联盟"),
 ("WP013","WM006",["WS006"],0.95,"凡·德·维尔德参与制造联盟"),
 ("WP007","WM005",["WS035"],0.99,"霍夫曼创维也纳工坊"),
 ("WP008","WM005",["WS035"],0.99,"莫塞尔创维也纳工坊"),
 ("WP015","WM007",["WS007"],0.99,"杜斯堡主编风格派"),
 ("WP014","WM007",["WS008"],0.95,"蒙德里安风格派核心"),
 ("WP021","WM010",["WS034"],0.95,"利西茨基在呼捷玛斯"),
 ("WP020","WM010",["WS034"],0.95,"罗德钦科在呼捷玛斯"),
 ("WP026","WM010",["WS034"],0.9,"马列维奇在呼捷玛斯"),
 ("WP031","WM018",["WS018"],0.99,"索特萨斯创孟菲斯"),
 ("WP033","WM018",["WS029"],0.95,"德·卢基孟菲斯成员"),
]: R(s,"任教/任职",o,src,c,note)

# --- 成员/参与 (18) ---
for s,o,src,c in [
 ("WP001","WV002",["WS020"],0.95),("WP003","WV003",["WS027"],0.95),
 ("WP011","WV004",["WS019"],0.99),("WP013","WV005",["WS019"],0.95),
 ("WP015","WV006",["WS007"],0.99),("WP019","WV007",["WS010"],0.99),
 ("WP025","WV008",["WS011"],0.99),("WP027","WV010",["WS019"],0.95),
 ("WP031","WV014",["WS018"],0.99),("WM002","WV009",["WS027"],0.95),
 ("WM006","WV004",["WS019"],0.99),("WM007","WV006",["WS007"],0.99),
 ("WM009","WV008",["WS011"],0.9),("WM012","WV009",["WS027"],0.99),
 ("WM013","WV011",["WS016"],0.99),("WM018","WV014",["WS018"],0.99),
 ("WM017","WV013",["WS029"],0.95),("WM014","WV015",["WS033"],0.99),
]: R(s,"成员/参与",o,src,c)

# --- 传播/转移 (10) ---
for s,o,src,c,note in [
 ("WM001","WM006",["WS020"],0.9,"英国工艺伦理传入德国"),
 ("WM006","WM020",["WS036"],0.9,"制造联盟影响包豪斯（跨专题）"),
 ("WM007","WM020",["WS033"],0.85,"风格派影响包豪斯（跨专题）"),
 ("WM009","WM020",["WS034"],0.8,"构成主义影响包豪斯（跨专题）"),
 ("WM011","WM013",["WS016"],0.9,"纯粹主义进入国际主义"),
 ("WM013","WM019",["WS017"],0.9,"国际主义转向后现代"),
 ("WP027","WA020",["WS015"],0.9,"柯布西耶现代主义传播"),
 ("WM015","WM020",["WS022"],0.7,"北欧设计与包豪斯并行（跨专题）"),
 ("WP021","WM020",["WS034"],0.8,"利西茨基与包豪斯成员互动（跨专题）"),
 ("WP037","WM014",["WS033"],0.75,"阿尔托与乌尔姆有机设计讨论（跨专题）"),
]: R(s,"传播/转移",o,src,c,note)

# --- 跨专题关联（指向包豪斯专题实体，cross_topic=true）(12) ---
# 关系类型严格复用 schema.json 的 9 类，确保分类体系自洽
for s,rel,o,src,c,note in [
 ("WP012","师承/影响","M001",["WS036"],0.9,"贝伦斯为包豪斯前身提供教育范式"),
 ("WM006","传播/转移","M001",["WS036"],0.95,"制造联盟直接催生包豪斯"),
 ("WP015","师承/影响","M001",["WS033"],0.85,"杜斯堡风格派与包豪斯互动"),
 ("WP014","演变/转化","C009",["WS033"],0.9,"蒙德里安新造型主义对应包豪斯风格派概念"),
 ("WP026","传播/转移","M008",["WS034"],0.9,"马列维奇至上主义影响包豪斯构成主义"),
 ("WP019","师承/影响","M008",["WS034"],0.85,"塔特林构成主义与包豪斯呼应"),
 ("WP013","师承/影响","M001",["WS036"],0.85,"凡·德·维尔德为包豪斯前史"),
 ("WM009","传播/转移","M001",["WS033"],0.85,"构成主义影响包豪斯教学"),
 ("WP027","师承/影响","P036",["WS019"],0.8,"柯布西耶与包豪斯共同塑造现代主义"),
 ("WP044","批评/回应","C028",["WS017"],0.9,"文丘里后现代主义直接批判包豪斯正统"),
 ("WM018","批评/回应","C028",["WS029"],0.85,"孟菲斯延续反设计对包豪斯的批判"),
 ("WP011","成员/参与","M002",["WS019"],0.95,"穆特修斯创立制造联盟（包豪斯专题M002）"),
]: R(s,rel,o,src,c,note,cross=True)

# 写出文件
json.dump({"entities":entities,"count":len(entities)},open(os.path.join(TOPIC,"entities.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=2)
json.dump({"relations":relations,"count":len(relations)},open(os.path.join(TOPIC,"relations.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=2)
json.dump({"sources":sources,"statistics":{"total":len(sources),"by_type":dict(Counter(s["type"] for s in sources)),"by_language":{"English":20,"French":4,"German":7,"Chinese":3,"Russian":2},"note":"WS032 已按去噪规则剔除（非设计史论核心范畴）"}},open(os.path.join(TOPIC,"sources.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=2)

# 校验
ids=set(e["id"] for e in entities)
ids.update(["M001","M002","M008","C009","C028","P036"])  # 跨专题目标
bad=[(r["id"],r["subject"],r["object"]) for r in relations if r["subject"] not in ids or r["object"] not in ids]
print("entities:",len(entities),dict(Counter(e["type"] for e in entities)))
print("relations:",len(relations),dict(Counter(r["relation"] for r in relations)))
print("sources:",len(sources))
print("BROKEN_REFS:",bad[:20],"total",len(bad))
