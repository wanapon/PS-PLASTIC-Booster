# -*- coding: utf-8 -*-
"""PS PLASTIC Facebook Booster - FREE organic-growth edition."""
import csv, tkinter as tk, webbrowser
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

PAGE_URL = "https://www.facebook.com/profile.php?id=100084734665230"

class App:
    def __init__(self, root):
        self.root = root
        root.title("PS PLASTIC Facebook Booster - FREE")
        root.geometry("880x630")
        root.minsize(740, 520)
        head = ttk.Frame(root, padding=15); head.pack(fill="x")
        ttk.Label(head, text="PS PLASTIC", font=("Tahoma", 20, "bold")).pack(anchor="w")
        ttk.Label(head, text="เครื่องมือช่วยเพิ่มผู้ติดตามแบบไม่เสียค่าโฆษณา").pack(anchor="w", pady=3)
        ttk.Button(head, text="เปิดหน้าเพจ Facebook", command=lambda: webbrowser.open(PAGE_URL)).pack(anchor="w", pady=5)
        nb = ttk.Notebook(root); nb.pack(fill="both", expand=True, padx=15, pady=8)
        self.p = ttk.Frame(nb, padding=12); self.c = ttk.Frame(nb, padding=12); self.s = ttk.Frame(nb, padding=12)
        nb.add(self.p, text="สร้างโพสต์ฟรี"); nb.add(self.c, text="วางแผนโพสต์"); nb.add(self.s, text="บันทึกผล")
        self.build_posts(); self.build_calendar(); self.build_stats()
        ttk.Label(root, text="ฟรี ไม่มีโฆษณาเสียเงิน ไม่มีเครดิตหรือค่าสมาชิก | ไม่ใช้บอทและไม่กดติดตามแทนผู้ใช้",
                  foreground="green", padding=8).pack(fill="x")

    def build_posts(self):
        f=self.p
        ttk.Label(f,text="ตัวช่วยเขียนโพสต์",font=("Tahoma",14,"bold")).pack(anchor="w")
        self.kind=tk.StringVar(value="แนะนำสินค้า")
        ttk.Label(f,text="ประเภทโพสต์").pack(anchor="w",pady=(10,3))
        ttk.Combobox(f,textvariable=self.kind,state="readonly",
          values=["แนะนำสินค้า","จุดเด่นสินค้า","เบื้องหลังโรงงาน","ให้ความรู้","ชวนแสดงความคิดเห็น"]).pack(fill="x")
        ttk.Label(f,text="สินค้า / หัวข้อ").pack(anchor="w",pady=(8,3))
        self.product=ttk.Entry(f); self.product.insert(0,"เช่น กระปุกพลาสติก PET"); self.product.pack(fill="x")
        ttk.Button(f,text="สร้างข้อความ",command=self.make_post).pack(anchor="w",pady=8)
        self.out=tk.Text(f,height=14,wrap="word",font=("Tahoma",10)); self.out.pack(fill="both",expand=True)
        ttk.Button(f,text="คัดลอกข้อความ",command=self.copy).pack(anchor="e",pady=6)

    def make_post(self):
        item=self.product.get().strip() or "บรรจุภัณฑ์พลาสติก"
        templates={
          "แนะนำสินค้า":f"กำลังมองหาบรรจุภัณฑ์สำหรับธุรกิจอยู่ไหมครับ?\\nPS PLASTIC ขอแนะนำ {item}\\nสนใจรายละเอียดหรือสอบถามการใช้งาน ทักข้อความหาเราได้เลยครับ\\n\\n#PSPLASTIC #บรรจุภัณฑ์พลาสติก #แพ็กเกจจิ้ง",
          "จุดเด่นสินค้า":f"แนะนำ {item} จาก PS PLASTIC\\nเลือกบรรจุภัณฑ์ให้เหมาะกับประเภทสินค้าและการใช้งาน\\nต้องการข้อมูลเพิ่มเติม ทักมาสอบถามได้ครับ\\n\\n#PSPLASTIC #บรรจุภัณฑ์",
          "เบื้องหลังโรงงาน":f"พาชมเบื้องหลังการทำงานของ PS PLASTIC กับ {item}\\nขอบคุณลูกค้าทุกท่านที่ไว้วางใจเรา\\n\\n#PSPLASTIC #โรงงาน #บรรจุภัณฑ์",
          "ให้ความรู้":f"เคล็ดลับเลือก {item} ให้เหมาะกับธุรกิจ\\nควรพิจารณาประเภทสินค้า วิธีจัดเก็บ และลักษณะการใช้งานก่อนเลือกบรรจุภัณฑ์\\nหากต้องการคำแนะนำ ทัก PS PLASTIC ได้ครับ\\n\\n#PSPLASTIC #ความรู้บรรจุภัณฑ์",
          "ชวนแสดงความคิดเห็น":f"อยากให้ PS PLASTIC นำเสนอข้อมูลเกี่ยวกับ {item} ด้านไหนเพิ่มเติมครับ?\\nคอมเมนต์บอกเราได้เลย เรายินดีนำไปทำเนื้อหาที่เป็นประโยชน์ครับ\\n\\n#PSPLASTIC"
        }
        self.out.delete("1.0","end"); self.out.insert("1.0",templates[self.kind.get()])

    def copy(self):
        t=self.out.get("1.0","end").strip()
        if not t: messagebox.showinfo("แจ้งเตือน","สร้างข้อความก่อนครับ"); return
        self.root.clipboard_clear(); self.root.clipboard_append(t)
        messagebox.showinfo("เรียบร้อย","คัดลอกข้อความแล้ว นำไปวางใน Facebook ได้เลย")

    def build_calendar(self):
        f=self.c
        ttk.Label(f,text="ตารางคอนเทนต์ฟรี",font=("Tahoma",14,"bold")).pack(anchor="w")
        ttk.Label(f,text="ตัวอย่าง: สินค้า 2 โพสต์ / Reels 2 คลิป / ความรู้ 1 โพสต์ / เบื้องหลัง 1 โพสต์ต่อสัปดาห์").pack(anchor="w",pady=8)
        form=ttk.Frame(f); form.pack(fill="x")
        self.d=tk.StringVar(value=datetime.now().strftime("%Y-%m-%d")); self.typ=tk.StringVar(value="โพสต์แนะนำสินค้า"); self.topic=tk.StringVar()
        ttk.Label(form,text="วันที่ YYYY-MM-DD").grid(row=0,column=0,sticky="w",pady=4); ttk.Entry(form,textvariable=self.d).grid(row=0,column=1,sticky="ew",padx=6)
        ttk.Label(form,text="ประเภท").grid(row=1,column=0,sticky="w",pady=4)
        ttk.Combobox(form,textvariable=self.typ,state="readonly",values=["โพสต์แนะนำสินค้า","คลิป Reels","ความรู้เกี่ยวกับบรรจุภัณฑ์","เบื้องหลังโรงงาน","รีวิว/คำถามลูกค้า"]).grid(row=1,column=1,sticky="ew",padx=6)
        ttk.Label(form,text="หัวข้อ").grid(row=2,column=0,sticky="w",pady=4); ttk.Entry(form,textvariable=self.topic).grid(row=2,column=1,sticky="ew",padx=6)
        form.columnconfigure(1,weight=1)
        ttk.Button(f,text="เพิ่มลงตาราง",command=self.add_plan).pack(anchor="e",pady=6)
        self.plans=ttk.Treeview(f,columns=("date","type","topic"),show="headings",height=13)
        for col,title,w in [("date","วันที่",120),("type","ประเภท",220),("topic","หัวข้อ",400)]:
            self.plans.heading(col,text=title); self.plans.column(col,width=w)
        self.plans.pack(fill="both",expand=True)

    def add_plan(self):
        try: datetime.strptime(self.d.get(),"%Y-%m-%d")
        except ValueError: messagebox.showerror("วันที่ไม่ถูกต้อง","ใช้รูปแบบ YYYY-MM-DD"); return
        self.plans.insert("","end",values=(self.d.get(),self.typ.get(),self.topic.get()))
        self.topic.set("")

    def build_stats(self):
        f=self.s
        ttk.Label(f,text="บันทึกผลจากหน้า Facebook",font=("Tahoma",14,"bold")).pack(anchor="w")
        form=ttk.Frame(f); form.pack(fill="x",pady=10)
        self.vars=[tk.StringVar(value=datetime.now().strftime("%Y-%m-%d")),tk.StringVar(),tk.StringVar(),tk.StringVar(),tk.StringVar()]
        for i,(label,var) in enumerate(zip(["วันที่","ผู้ติดตามเพิ่ม","ยอดไลก์","ความคิดเห็น","หมายเหตุ"],self.vars)):
            ttk.Label(form,text=label).grid(row=i,column=0,sticky="w",pady=4); ttk.Entry(form,textvariable=var).grid(row=i,column=1,sticky="ew",padx=6,pady=4)
        form.columnconfigure(1,weight=1)
        ttk.Button(form,text="บันทึกข้อมูล",command=self.add_stat).grid(row=5,column=1,sticky="e",pady=6)
        self.table=ttk.Treeview(f,columns=("date","followers","likes","comments","note"),show="headings",height=11)
        for col,title,w in [("date","วันที่",110),("followers","ผู้ติดตามเพิ่ม",110),("likes","ไลก์",80),("comments","ความคิดเห็น",100),("note","หมายเหตุ",300)]:
            self.table.heading(col,text=title); self.table.column(col,width=w)
        self.table.pack(fill="both",expand=True)
        ttk.Button(f,text="ส่งออก CSV",command=self.export).pack(anchor="e",pady=6)

    def add_stat(self):
        self.table.insert("","end",values=tuple(v.get() for v in self.vars))
        for v in self.vars[1:]: v.set("")

    def export(self):
        rows=[self.table.item(i,"values") for i in self.table.get_children()]
        if not rows: messagebox.showinfo("ไม่มีข้อมูล","ยังไม่มีข้อมูล"); return
        path=filedialog.asksaveasfilename(defaultextension=".csv",initialfile="PS_PLASTIC_Results.csv",filetypes=[("CSV","*.csv")])
        if not path:return
        with open(path,"w",newline="",encoding="utf-8-sig") as fp:
            w=csv.writer(fp); w.writerow(["วันที่","ผู้ติดตามเพิ่ม","ไลก์","ความคิดเห็น","หมายเหตุ"]); w.writerows(rows)
        messagebox.showinfo("สำเร็จ","ส่งออก CSV เรียบร้อย")

if __name__=="__main__":
    root=tk.Tk(); App(root); root.mainloop()
