# -*- coding: utf-8 -*-
"""
PS PLASTIC Facebook Booster
Windows desktop helper for planning legitimate Facebook growth campaigns.
This tool does NOT automate likes/follows, create fake accounts, or bypass Facebook controls.
"""
import csv
import os
import webbrowser
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

PAGE_URL = "https://www.facebook.com/profile.php?id=100084734665230"
BUSINESS_SUITE_URL = "https://business.facebook.com/latest/"
CSV_FILE = "ps_plastic_campaigns.csv"

class BoosterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PS PLASTIC Facebook Booster")
        self.root.geometry("900x680")
        self.root.minsize(780, 580)
        self.rows = []

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        header = ttk.Frame(root, padding=(18, 14))
        header.pack(fill="x")
        ttk.Label(header, text="PS PLASTIC", font=("Tahoma", 20, "bold")).pack(anchor="w")
        ttk.Label(header, text="Facebook Booster | เครื่องมือช่วยวางแผนเพิ่มผู้ติดตามจริง",
                  font=("Tahoma", 10)).pack(anchor="w", pady=(3, 0))

        links = ttk.Frame(root, padding=(18, 0, 18, 10))
        links.pack(fill="x")
        ttk.Button(links, text="เปิดหน้าเพจ Facebook", command=lambda: webbrowser.open(PAGE_URL)).pack(side="left", padx=(0, 8))
        ttk.Button(links, text="เปิด Meta Business Suite", command=lambda: webbrowser.open(BUSINESS_SUITE_URL)).pack(side="left")

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=18, pady=8)

        self.campaign_tab = ttk.Frame(notebook, padding=14)
        self.content_tab = ttk.Frame(notebook, padding=14)
        self.report_tab = ttk.Frame(notebook, padding=14)
        notebook.add(self.campaign_tab, text="แคมเปญ")
        notebook.add(self.content_tab, text="ช่วยเขียนโพสต์")
        notebook.add(self.report_tab, text="บันทึกผล")

        self.build_campaign_tab()
        self.build_content_tab()
        self.build_report_tab()

        footer = ttk.Label(root, text="หมายเหตุ: โปรแกรมนี้ช่วยวางแผนและบันทึกผล ไม่ปั๊มยอดไลก์/ผู้ติดตาม และไม่เข้าถึงบัญชี Facebook โดยตรง",
                           foreground="#555", padding=(18, 4))
        footer.pack(fill="x")

    def build_campaign_tab(self):
        f = self.campaign_tab
        ttk.Label(f, text="สร้างแคมเปญเพิ่มผู้ติดตาม", font=("Tahoma", 14, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))
        self.name_var = tk.StringVar(value="แนะนำสินค้า PS PLASTIC")
        self.goal_var = tk.StringVar(value="เพิ่มผู้ติดตามที่สนใจบรรจุภัณฑ์")
        self.budget_var = tk.StringVar(value="150")
        self.days_var = tk.StringVar(value="7")
        self.audience_var = tk.StringVar(value="ผู้ประกอบการอาหาร ร้านค้า โรงงาน และธุรกิจบรรจุภัณฑ์")
        fields = [
            ("ชื่อแคมเปญ", self.name_var),
            ("เป้าหมาย", self.goal_var),
            ("งบประมาณต่อวัน (บาท)", self.budget_var),
            ("ระยะเวลา (วัน)", self.days_var),
            ("กลุ่มเป้าหมาย", self.audience_var),
        ]
        for i, (label, var) in enumerate(fields, start=1):
            ttk.Label(f, text=label).grid(row=i, column=0, sticky="w", pady=6)
            ttk.Entry(f, textvariable=var, width=65).grid(row=i, column=1, sticky="ew", pady=6)
        f.columnconfigure(1, weight=1)

        ttk.Label(f, text="ขั้นตอนแนะนำ", font=("Tahoma", 11, "bold")).grid(row=6, column=0, columnspan=2, sticky="w", pady=(18, 6))
        steps = [
            "1. เตรียมภาพสินค้า/คลิปสั้นที่เห็นสินค้าและการใช้งานชัดเจน",
            "2. เปิด Meta Business Suite แล้วเลือกโปรโมตโพสต์หรือสร้างโฆษณา",
            "3. เลือกกลุ่มเป้าหมายที่เกี่ยวข้องกับบรรจุภัณฑ์และธุรกิจอาหาร",
            "4. เริ่มงบประมาณตามที่กำหนด และตรวจสอบผลทุกวัน",
            "5. บันทึกยอดผู้ติดตามและผลลัพธ์ในแท็บ “บันทึกผล”",
        ]
        for j, s in enumerate(steps, start=7):
            ttk.Label(f, text=s, wraplength=720).grid(row=j, column=0, columnspan=2, sticky="w", pady=3)

        ttk.Button(f, text="บันทึกแคมเปญลงรายการ", command=self.save_campaign).grid(row=12, column=1, sticky="e", pady=18)

    def build_content_tab(self):
        f = self.content_tab
        ttk.Label(f, text="ตัวช่วยร่างข้อความโพสต์", font=("Tahoma", 14, "bold")).pack(anchor="w")
        ttk.Label(f, text="เลือกประเภทโพสต์").pack(anchor="w", pady=(12, 4))
        self.post_type = tk.StringVar(value="แนะนำสินค้า")
        combo = ttk.Combobox(f, textvariable=self.post_type, state="readonly",
                             values=["แนะนำสินค้า", "จุดเด่นสินค้า", "เบื้องหลังโรงงาน", "ชวนสอบถามราคา"])
        combo.pack(fill="x")
        ttk.Label(f, text="ชื่อสินค้า / รายละเอียดเพิ่มเติม").pack(anchor="w", pady=(12, 4))
        self.product_entry = ttk.Entry(f)
        self.product_entry.insert(0, "เช่น กระปุกพลาสติก PET / ขวดพลาสติก")
        self.product_entry.pack(fill="x")
        ttk.Button(f, text="สร้างข้อความตัวอย่าง", command=self.generate_post).pack(anchor="w", pady=12)
        self.post_text = tk.Text(f, height=13, wrap="word", font=("Tahoma", 10))
        self.post_text.pack(fill="both", expand=True)
        ttk.Button(f, text="คัดลอกข้อความ", command=self.copy_post).pack(anchor="e", pady=8)

    def generate_post(self):
        kind = self.post_type.get()
        product = self.product_entry.get().strip() or "บรรจุภัณฑ์พลาสติก"
        templates = {
            "แนะนำสินค้า": f"กำลังมองหาบรรจุภัณฑ์สำหรับธุรกิจอยู่หรือไม่?\\nPS PLASTIC ขอแนะนำ {product}\\nเหมาะสำหรับผู้ประกอบการที่ต้องการบรรจุภัณฑ์ใช้งานสะดวกและดูดี\\nสนใจรายละเอียดหรือสอบถามราคา ทักข้อความหาเราได้เลยครับ\\n\\n#PSPLASTIC #บรรจุภัณฑ์พลาสติก #แพ็กเกจจิ้ง",
            "จุดเด่นสินค้า": f"ทำไมควรเลือก {product}?\\n• เลือกใช้ให้เหมาะกับลักษณะสินค้า\\n• ช่วยให้การจัดเก็บและบรรจุสะดวก\\n• เหมาะสำหรับธุรกิจอาหารและผู้ประกอบการ\\n\\nต้องการข้อมูลเพิ่มเติมหรือราคา ทักหา PS PLASTIC ได้เลยครับ\\n#PSPLASTIC #บรรจุภัณฑ์",
            "เบื้องหลังโรงงาน": f"พาชมเบื้องหลังการทำงานของ PS PLASTIC\\nวันนี้เราพามาดู {product} ตั้งแต่การเตรียมสินค้าไปจนถึงการจัดส่ง\\nขอบคุณลูกค้าทุกท่านที่ไว้วางใจเรา\\n\\nสนใจสินค้า ติดต่อสอบถามทางข้อความได้ครับ\\n#PSPLASTIC #โรงงาน #บรรจุภัณฑ์",
            "ชวนสอบถามราคา": f"กำลังหา {product} สำหรับร้านค้าหรือโรงงานของคุณอยู่ไหม?\\nส่งรายละเอียดการใช้งานหรือจำนวนที่ต้องการมาสอบถามกับ PS PLASTIC ได้เลย\\nเรายินดีให้ข้อมูลเพื่อช่วยเลือกบรรจุภัณฑ์ให้เหมาะกับงานของคุณครับ\\n\\n#PSPLASTIC #สอบถามราคา #บรรจุภัณฑ์พลาสติก",
        }
        self.post_text.delete("1.0", "end")
        self.post_text.insert("1.0", templates[kind])

    def copy_post(self):
        text = self.post_text.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("ยังไม่มีข้อความ", "กรุณาสร้างข้อความโพสต์ก่อนครับ")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("คัดลอกแล้ว", "คัดลอกข้อความเรียบร้อย สามารถนำไปวางใน Facebook ได้ครับ")

    def build_report_tab(self):
        f = self.report_tab
        ttk.Label(f, text="บันทึกผลแคมเปญ", font=("Tahoma", 14, "bold")).pack(anchor="w")
        form = ttk.Frame(f)
        form.pack(fill="x", pady=12)
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.followers_var = tk.StringVar()
        self.likes_var = tk.StringVar()
        self.spend_var = tk.StringVar()
        self.note_var = tk.StringVar()
        entries = [("วันที่", self.date_var), ("ผู้ติดตามเพิ่ม", self.followers_var),
                   ("ยอดไลก์", self.likes_var), ("ค่าโฆษณา (บาท)", self.spend_var),
                   ("หมายเหตุ", self.note_var)]
        for i, (label, var) in enumerate(entries):
            ttk.Label(form, text=label).grid(row=i, column=0, sticky="w", padx=(0, 10), pady=4)
            ttk.Entry(form, textvariable=var, width=55).grid(row=i, column=1, sticky="ew", pady=4)
        form.columnconfigure(1, weight=1)
        ttk.Button(form, text="เพิ่มข้อมูล", command=self.add_result).grid(row=len(entries), column=1, sticky="e", pady=8)

        cols = ("date", "followers", "likes", "spend", "note")
        self.tree = ttk.Treeview(f, columns=cols, show="headings", height=10)
        headings = [("date", "วันที่"), ("followers", "ผู้ติดตามเพิ่ม"), ("likes", "ยอดไลก์"),
                    ("spend", "ค่าโฆษณา"), ("note", "หมายเหตุ")]
        for col, title in headings:
            self.tree.heading(col, text=title)
        self.tree.column("date", width=100)
        self.tree.column("followers", width=110, anchor="center")
        self.tree.column("likes", width=90, anchor="center")
        self.tree.column("spend", width=100, anchor="center")
        self.tree.column("note", width=300)
        self.tree.pack(fill="both", expand=True, pady=8)
        buttons = ttk.Frame(f)
        buttons.pack(fill="x")
        ttk.Button(buttons, text="ส่งออกเป็น CSV", command=self.export_csv).pack(side="right")

    def add_result(self):
        values = [self.date_var.get().strip(), self.followers_var.get().strip(),
                  self.likes_var.get().strip(), self.spend_var.get().strip(), self.note_var.get().strip()]
        if not values[0]:
            messagebox.showwarning("ข้อมูลไม่ครบ", "กรุณาระบุวันที่")
            return
        self.tree.insert("", "end", values=values)
        for var in (self.followers_var, self.likes_var, self.spend_var, self.note_var):
            var.set("")

    def save_campaign(self):
        try:
            budget = float(self.budget_var.get())
            days = int(self.days_var.get())
            if budget < 0 or days < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror("ตรวจสอบข้อมูล", "งบประมาณต้องเป็นตัวเลข และระยะเวลาต้องเป็นจำนวนวันตั้งแต่ 1 วันขึ้นไป")
            return
        total = budget * days
        messagebox.showinfo("บันทึกแคมเปญแล้ว",
            f"ชื่อ: {self.name_var.get()}\\nเป้าหมาย: {self.goal_var.get()}\\nงบรวมที่วางแผน: {total:,.2f} บาท\\n\\nโปรแกรมจะไม่เริ่มใช้เงินหรือเผยแพร่โฆษณาเอง กรุณาตรวจสอบรายละเอียดใน Meta Business Suite ก่อนยืนยัน")

    def export_csv(self):
        rows = [self.tree.item(item, "values") for item in self.tree.get_children()]
        if not rows:
            messagebox.showinfo("ไม่มีข้อมูล", "ยังไม่มีข้อมูลให้ส่งออก")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv", initialfile=CSV_FILE,
                                            filetypes=[("CSV files", "*.csv")])
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(["วันที่", "ผู้ติดตามเพิ่ม", "ยอดไลก์", "ค่าโฆษณา (บาท)", "หมายเหตุ"])
            writer.writerows(rows)
        messagebox.showinfo("ส่งออกสำเร็จ", f"บันทึกไฟล์แล้ว:\\n{path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = BoosterApp(root)
    root.mainloop()
