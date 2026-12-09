import random, datetime
random.seed(2026)
L=[]
L.append("""CREATE TABLE products(sku TEXT PRIMARY KEY, name TEXT, category TEXT, price REAL, std_cost REAL, launch_date TEXT);
CREATE TABLE sales(order_id TEXT PRIMARY KEY, order_date TEXT, sku TEXT, channel TEXT, region TEXT, qty INTEGER, unit_price REAL, amount REAL);
CREATE TABLE bom(sku TEXT, part_no TEXT, part_name TEXT, qty INTEGER, unit_cost REAL);
CREATE TABLE inventory(part_no TEXT, warehouse TEXT, qty INTEGER, unit_cost REAL, last_in_date TEXT);
CREATE TABLE expenses(month TEXT, dept TEXT, account TEXT, amount REAL);
CREATE TABLE vouchers(voucher_no TEXT, v_date TEXT, account TEXT, debit REAL, credit REAL, memo TEXT);
CREATE TABLE assets(asset_id TEXT PRIMARY KEY, name TEXT, dept TEXT, cost REAL, start_date TEXT, life_years INTEGER);""")
prods=[("G100","AI 眼镜 Lite","AI眼镜",1999,1150,"2026-03-01"),("G200","AI 眼镜 Pro","AI眼镜",3499,1980,"2026-06-18"),
("G300","拍摄眼镜 Cam","拍摄眼镜",2499,1420,"2025-11-11"),("G400","翻译眼镜 Talk","AI眼镜",2999,1760,"2026-09-01"),
("A100","充电眼镜盒","配件",299,95,"2025-11-11"),("A200","近视镜片套件","配件",399,120,"2025-11-11")]
def q(v): return "NULL" if v is None else (repr(v) if not isinstance(v,str) else "'"+v.replace("'","''")+"'")
def ins(t,rows):
    for r in rows: L.append(f"INSERT INTO {t} VALUES({','.join(q(x) for x in r)});")
ins("products",prods)
chs=["线上","门店","运营商","企业"]; regs=["华东","华南","华北","西南","海外"]
rows=[]; n=1
for m in range(7,13):
    for _ in range(14):
        p=random.choices(prods,weights=[5,3,2,2,3,2])[0]
        if p[5]>f"2026-{m:02d}-28": continue
        ch=random.choices(chs,weights=[5,3,2,1])[0]; rg=random.choices(regs,weights=[4,3,2,1,1])[0]
        qty=random.choice([5,10,20,30,50,80,100,150]) if ch!="企业" else random.choice([200,300,500])
        disc={"线上":0.92,"门店":1.0,"运营商":0.85,"企业":0.8}[ch]
        up=round(p[3]*disc,0); d=f"2026-{m:02d}-{random.randint(1,28):02d}"
        rows.append((f"SO{n:04d}",d,p[0],ch,rg,qty,up,round(up*qty,2))); n+=1
rows.sort(key=lambda r:r[1])
rows=[(f"SO{i+1:04d}",)+r[1:] for i,r in enumerate(rows)]
ins("sales",rows)
parts={"P01":("SoC 芯片",420),"P02":("摄像头模组",160),"P03":("光波导镜片",380),"P04":("电池 300mAh",45),"P05":("麦克风阵列",38),
"P06":("扬声器",22),"P07":("镜框结构件",65),"P08":("主板 PCB",90),"P09":("包装",18),"P10":("Micro-LED 显示",520),"P11":("锂电池 2000mAh",40),"P12":("树脂镜片",30)}
bom={"G100":{"P01":1,"P02":1,"P04":1,"P05":1,"P06":2,"P07":1,"P08":1,"P09":1},
"G200":{"P01":1,"P02":1,"P03":2,"P10":1,"P04":1,"P05":1,"P06":2,"P07":1,"P08":1,"P09":1},
"G300":{"P01":1,"P02":2,"P04":1,"P05":1,"P06":2,"P07":1,"P08":1,"P09":1},
"G400":{"P01":1,"P03":2,"P04":1,"P05":2,"P06":2,"P07":1,"P08":1,"P09":1},
"A100":{"P11":1,"P09":1},"A200":{"P12":2,"P09":1}}
ins("bom",[(s,p,parts[p][0],k,parts[p][1]) for s,d in bom.items() for p,k in d.items()])
inv=[]
for p,(nm,c) in parts.items():
    for wh in ["深圳仓","苏州仓"]:
        if random.random()<0.25: continue
        inv.append((p,wh,random.choice([0,120,300,800,1500,2600,4000]),c,f"2026-{random.randint(5,12):02d}-{random.randint(1,28):02d}"))
inv.append(("P99","深圳仓",500,12.5,"2025-08-15"))
ins("inventory",inv)
exp=[]
for m in range(7,13):
    for dept,accs in {"研发部":{"人工":180,"物料试制":40,"差旅":8},"销售部":{"人工":90,"广告":60,"差旅":15,"渠道返利":30},"管理部":{"人工":50,"办公":10,"租金":25}}.items():
        for a,b in accs.items():
            v=round(b*2000*random.uniform(0.85,1.25),2)
            if dept=="销售部" and a=="广告" and m in (9,11): v=round(v*2.2,2)
            exp.append((f"2026-{m:02d}",dept,a,v))
ins("expenses",exp)
vs=[]; k=1
for r in rows[:30]:
    vs.append((f"V{k:04d}",r[1],"1122 应收账款",r[7],0,f"销售 {r[0]}")); vs.append((f"V{k:04d}",r[1],"6001 主营业务收入",0,r[7],f"销售 {r[0]}")); k+=1
vs.append((f"V{k:04d}","2026-07-31","6601 销售费用",58000,0,"7 月广告费")); vs.append((f"V{k:04d}","2026-07-31","2202 应付账款",0,57800,"7 月广告费"))
ins("vouchers",vs)
ins("assets",[("FA001","SMT 贴片线","生产部",3200000,"2025-01-01",10),("FA002","光学检测设备","生产部",860000,"2025-06-01",5),
("FA003","研发服务器","研发部",420000,"2026-01-01",3),("FA004","门店展示柜（上海）","销售部",150000,"2026-03-01",5),
("FA005","办公电脑一批","管理部",96000,"2026-02-01",3),("FA006","3D 打印机","研发部",180000,"2026-07-01",5)])
open("ai_glasses.sql","w").write("\n".join(L)+"\n")
print(len(rows),"sales",len(inv),"inv",len(exp),"exp",len(vs),"vouch")
