import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
import time
import subprocess

class PoELfinalHelper:
    def __init__(self, root):
        self.root = root
        self.root.title("PoE 3.28 開荒助手 Pro")
        
        # 1. 基礎參數
        self.width = 360
        self.height = 750
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True) 
        self.root.configure(bg='#1e1e1e')

        self.config_file = "poe_config.json"
        self.data_file = "攻略路線.txt"
        
        # 2. 初始化變數
        self.checked_states = {}
        self.start_time = 0
        self.elapsed_time = 0
        self.running = False
        self.alpha_val = 0.9

        self.init_default_data()
        self.load_data()
        self.load_config()
        
        # 3. 設定介面
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.attributes("-alpha", self.alpha_val)
        self.setup_ui()
        self.update_timer()

    def init_default_data(self):
        """完整的 1-10 章詳細任務清單"""
        if not os.path.exists(self.data_file):
            full_guide = (
                "【第一章：獅眼守望】\n● 絕望岩灘：殺死希拉克進城\n● 暮光海灘：踩點 -> 炙熱鹽沼 (打破三個鳥蛋)\n● 海潮地穴：踩點 -> 回暮光海灘 -> 海潮孤島\n● 海潮孤島：殺酷寒之使拿醫藥箱 (回城領跑速水)\n● 水聲之淵：殺死深淵巨蟹 (天賦點)\n● 禁靈之獄下層：完成迷宮試煉①\n● 禁靈之獄上層：殺死典獄長布魯圖斯\n● 魅影船墓：找不滅之火 -> 殺費爾船長 (天賦點)\n● 怨忿之窟深處：擊殺莫薇兒 (進第二章)\n\n"
                "【第二章：森林營地】\n● 獸穴：殺死白色巨獸 (領第二支水)\n● 罪孽之殿第二層：完成試煉② -> 拿寶石\n● 靜謐陵墓：完成試煉③ -> 拿黃金之手 (天賦點)\n● 西部密林：殺巨蛛之母 -> 殺阿特力隊長 (天賦點)\n● 盜賊任務：殺或幫阿莉雅/克雷頓/歐克 (天賦獎勵)\n● 濕地：殺歐克 -> 移除樹根 -> 瓦爾廢墟\n● 北部密林：踩點 -> 瀑布洞穴 (拿跑速工藝)\n● 古金字塔：擊殺瓦爾超靈 (進第三章)\n\n"
                "【第三章：薩恩營地】\n● 火葬場：完成試煉④ -> 擊敗派蒂拿手鐲 (防禦工藝)\n● 下水道：收集 3 個半身像 (天賦點)\n● 市集地帶：黑石陵寢完成試煉⑤ (元素攻擊工藝)\n● 激戰廣場：拿絲帶線軸 -> 不朽海港拿亞硫酸\n● 日耀神殿：與達拉對話拿煉獄之粉 (火傷工藝)\n● 月影神殿：擊退派蒂拿神塔之鑰 (電傷工藝)\n● 皇家花園：完成試煉⑥ -> 拿全能力工藝\n● 圖書館：找四張書頁 (解鎖寶石購買)\n● 塔頂：擊殺神主 (進第四章)\n\n"
                "【第四章：統治者之殿】\n● 乾凅湖岸：擊殺福爾 (拿紅旗)\n● 漆黑礦坑：釋放迪虛瑞特精神 (天賦點)\n● 水晶礦脈：踩點 (拿冰傷工藝)\n● 岡姆的堡壘：擊殺岡姆拿憤怒之眼 (連線工藝)\n● 大競技場：擊殺德拉索拿慾望之眼 (插槽工藝)\n● 獸腹：擊殺派蒂 (元素抗性工藝)\n● 育靈之室：殺德瑞/馬雷葛羅/薛朗\n● 黑靈核心：擊殺馬拉凱 (進第五章)\n\n"
                "【第五章：監守高塔】\n● 鎮壓地帶：拿探測棒 -> 殺判官卡斯蒂克斯\n● 無罪之室：擊殺聖宗與善\n● 葬骨禮堂：拿純淨之印 (天賦點/工藝)\n● 聖物間：拿齊三個聖物 (天賦點)\n● 聖堂屋頂：擊殺奇塔弗 (抗性 -30%)\n\n"
                "【第六章：獅眼守望 (重返)】\n● 絕望岩灘：全清圖 (解鎖莉莉全寶石)\n● 炙熱鹽沼：擊殺拜恥女王 (拿征服之眼)\n● 卡魯堡壘：擊殺圖克瑪哈 (天賦點/工藝)\n● 禁靈之獄：完成試煉⑦ -> 殺薜朗\n● 災變峽谷：擊殺艾貝拉斯 (天賦點)\n● 濕地：擊殺傀儡女王瑞斯拉薩 (天賦點)\n● 絕望烽塔：點火送黑旗 (工藝)\n● 海洋王座：擊殺海洋王 (進第七章)\n\n"
                "【第七章：橋墩營地】\n● 靜謐陵墓：完成試煉⑧ -> 拿馬雷葛羅的地圖\n● 罪孽之殿：放入地圖進書房 -> 殺馬雷葛羅拿毒液\n● 罪孽之殿第二層：完成試煉⑨\n● 絕望之巢：擊殺葛魯斯寇 (天賦點)\n● 驚魂樹洞：抓 7 隻螢火蟲\n● 堤道：拿奇夏拉之星 (天賦點/工藝)\n● 艾爾卡莉之網：擊殺艾爾卡莉 (進第八章)\n\n"
                "【第八章：薩恩營地 (重返)】\n● 德瑞的腐化池：擊殺德瑞\n● 甦醒奇點：擊殺托爾曼 (天賦點)\n● 糧儲關口：擊殺古靈軍團 (天賦點)\n● 日耀神殿：擊殺諸神晨曦 (日耀之石/工藝)\n● 月耀神殿：擊殺諸神黃昏 (月影之石/工藝)\n● 大浴場：完成試煉⑩ (工藝)\n● 恐懼之沼：擊殺伊果 (天賦點)\n● 天壇：擊殺日耀與月影雙神 (進第九章)\n\n"
                "【第九章：統治者之殿 (重返)】\n● 瓦斯堤里荒漠：找風暴之刃 (工藝)\n● 沸騰湖泊：殺巨蜥拿蜥毒 (工藝)\n● 沙瀑流坑：擊殺夏卡莉女神 (天賦點)\n● 隧道遺跡：完成試煉⑪ (工藝)\n● 颶風神殿：擊殺卡洛翰 (天賦點)\n● 煉油廠：殺艾達將軍拿查爾森之粉\n● 黑靈之核：擊殺墮道三巨頭 (進第十章)\n\n"
                "【第十章：奧瑞亞的碼頭】\n● 聖堂屋頂：救班恩\n● 葬骨禮堂：完成試煉⑫ (天賦點/工藝)\n● 鎮壓地帶：擊殺范尼達 (天賦點)\n● 褻瀆之室：擊殺伊爾莉斯 (純淨之杖/工藝)\n● 祭壇：擊殺奇塔弗 (抗性再 -30%)\n※ 終章提醒：打 /passives 確認 24 點天賦是否拿齊！\n"
            )
            with open(self.data_file, "w", encoding="utf-8") as f:
                f.write(full_guide)

    def load_data(self):
        with open(self.data_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
        self.act_data = {}
        current_act = "未分類"
        for line in lines:
            line = line.strip()
            if not line: continue
            if line.startswith("【") and line.endswith("】"):
                current_act = line[1:-1]; self.act_data[current_act] = []
            else:
                if current_act not in self.act_data: self.act_data[current_act] = []
                self.act_data[current_act].append(line)
        self.acts = list(self.act_data.keys())
        self.current_act_idx = 0

    def load_config(self):
        if os.path.exists(self.config_file):
            with open(self.config_file, "r", encoding="utf-8") as f:
                conf = json.load(f)
                self.current_act_idx = conf.get("last_act", 0)
                self.checked_states = conf.get("checked", {})
                self.elapsed_time = conf.get("time", 0)
                self.alpha_val = conf.get("alpha", 0.9)
                self.width = conf.get("width", 360)
                self.height = conf.get("height", 750)

    def save_config(self):
        conf = {
            "last_act": self.current_act_idx, "checked": self.checked_states, 
            "time": self.elapsed_time, "alpha": self.alpha_val,
            "width": self.root.winfo_width(), "height": self.root.winfo_height()
        }
        with open(self.config_file, "w", encoding="utf-8") as f:
            json.dump(conf, f, ensure_ascii=False)

    def setup_ui(self):
        # 標題列
        header = tk.Frame(self.root, bg='#2c3e50', cursor="fleur")
        header.pack(fill=tk.X)
        header.bind("<Button-1>", self.start_move); header.bind("<B1-Motion>", self.do_move)
        tk.Label(header, text="PoE 助手 (完整功能版)", fg="white", bg='#2c3e50', font=("Microsoft JhengHei", 9)).pack(side=tk.LEFT, padx=10)
        tk.Button(header, text="✕", command=self.root.quit, bg="#c0392b", fg="white", bd=0, padx=8).pack(side=tk.RIGHT)

        # 計時器
        top = tk.Frame(self.root, bg='#1e1e1e')
        top.pack(fill=tk.X, pady=5)
        self.time_label = tk.Label(top, text="00:00:00", fg="#2ecc71", bg="#1e1e1e", font=("Consolas", 22, "bold"))
        self.time_label.pack()

        # 透明度控制 (回歸！)
        alpha_f = tk.Frame(self.root, bg='#1e1e1e')
        alpha_f.pack(fill=tk.X, padx=10)
        tk.Label(alpha_f, text="透明度:", fg="#7f8c8d", bg="#1e1e1e", font=("Microsoft JhengHei", 9)).pack(side=tk.LEFT)
        self.alpha_scale = tk.Scale(alpha_f, from_=0.1, to=1.0, resolution=0.05, orient=tk.HORIZONTAL, 
                                    command=self.change_alpha, bg="#1e1e1e", fg="white", highlightthickness=0, length=200)
        self.alpha_scale.set(self.alpha_val)
        self.alpha_scale.pack(side=tk.LEFT, padx=5)
        
        # 導航
        nav = tk.Frame(self.root, bg='#1e1e1e')
        nav.pack(fill=tk.X, pady=5)
        tk.Button(nav, text="◀", command=self.prev_act, bg="#444", fg="white", bd=0, width=3).pack(side=tk.LEFT, padx=10)
        self.act_label = tk.Label(nav, text=self.acts[self.current_act_idx], fg="#f1c40f", bg="#1e1e1e", font=("Microsoft JhengHei", 12, "bold"))
        self.act_label.pack(side=tk.LEFT, expand=True)
        tk.Button(nav, text="▶", command=self.next_act, bg="#444", fg="white", bd=0, width=3).pack(side=tk.RIGHT, padx=10)

        # 任務區 (捲軸 + 滾輪)
        container = tk.Frame(self.root, bg='#1e1e1e')
        container.pack(fill="both", expand=True, padx=5, pady=(0, 40)) 
        self.canvas = tk.Canvas(container, bg='#1e1e1e', highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.task_frame = tk.Frame(self.canvas, bg='#1e1e1e')
        
        self.task_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas_win = self.canvas.create_window((0, 0), window=self.task_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(self.canvas_win, width=e.width))
        
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)
        
        self.refresh_tasks()

        # 底部按鈕區
        footer = tk.Frame(self.root, bg='#2c3e50')
        footer.place(relx=0, rely=1.0, anchor="sw", relwidth=1.0, height=35)
        
        self.timer_btn = tk.Button(footer, text="計時", command=self.toggle_timer, bg="#34495e", fg="white", font=("Microsoft JhengHei", 9), bd=0)
        self.timer_btn.pack(side=tk.LEFT, expand=True, fill="both")
        
        tk.Button(footer, text="重置", command=self.reset_all_progress, bg="#e67e22", fg="white", font=("Microsoft JhengHei", 9), bd=0).pack(side=tk.LEFT, expand=True, fill="both")
        tk.Button(footer, text="修改", command=self.open_editor, bg="#27ae60", fg="white", font=("Microsoft JhengHei", 9), bd=0).pack(side=tk.LEFT, expand=True, fill="both")

        # ◢ 縮放手柄
        self.grip = tk.Label(self.root, text="◢", fg="#f1c40f", bg="#2c3e50", cursor="size_nw_se", font=("Arial", 14, "bold"))
        self.grip.place(relx=1.0, rely=1.0, anchor="se")
        self.grip.bind("<Button-1>", self.start_resize)
        self.grip.bind("<B1-Motion>", self.do_resize)

        self.root.bind_all("<F10>", self.toggle_visible)

    def change_alpha(self, val):
        self.alpha_val = float(val)
        self.root.attributes("-alpha", self.alpha_val)
        self.save_config()

    def on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def toggle_timer(self):
        if self.running:
            self.running = False
            self.timer_btn.config(text="計時", bg="#34495e")
        else:
            self.running = True
            self.start_time = time.time() - self.elapsed_time
            self.timer_btn.config(text="暫停", bg="#e74c3c")
    
    def refresh_tasks(self):
        for w in self.task_frame.winfo_children(): w.destroy()
        act = self.acts[self.current_act_idx]
        for task in self.act_data.get(act, []):
            var = tk.BooleanVar()
            key = f"{act}_{task}"
            if self.checked_states.get(key): var.set(True)
            cb = tk.Checkbutton(
                self.task_frame, text=task, variable=var, 
                command=lambda k=key, v=var: self.on_check(k, v),
                bg='#1e1e1e', fg='#bdc3c7', selectcolor='#2c3e50', activebackground='#1e1e1e', 
                font=("Microsoft JhengHei", 11), 
                wraplength=self.root.winfo_width()-60,
                anchor="w", justify="left"
            )
            cb.pack(anchor="nw", pady=3, fill="x", padx=10)

    def update_timer(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            m, s = divmod(int(self.elapsed_time), 60); h, m = divmod(m, 60)
            self.time_label.config(text=f"{h:02d}:{m:02d}:{s:02d}")
        self.root.after(100, self.update_timer)

    def on_check(self, k, v): self.checked_states[k] = v.get(); self.save_config()
    def next_act(self): self.current_act_idx = (self.current_act_idx+1)%len(self.acts); self.act_label.config(text=self.acts[self.current_act_idx]); self.refresh_tasks(); self.save_config()
    def prev_act(self): self.current_act_idx = (self.current_act_idx-1)%len(self.acts); self.act_label.config(text=self.acts[self.current_act_idx]); self.refresh_tasks(); self.save_config()
    def open_editor(self): os.startfile(self.data_file) if os.name == 'nt' else subprocess.call(['open', self.data_file])
    def toggle_visible(self, e=None): self.root.attributes("-alpha", 0.0 if self.root.attributes("-alpha") > 0 else self.alpha_val)
    def reset_all_progress(self):
        if messagebox.askyesno("確認", "重置進度？"):
            self.checked_states = {}; self.current_act_idx = 0; self.elapsed_time = 0; self.running = False;
            self.timer_btn.config(text="計時", bg="#34495e")
            self.time_label.config(text="00:00:00"); self.act_label.config(text=self.acts[0]); self.refresh_tasks(); self.save_config()

    def start_move(self, e): self.x, self.y = e.x, e.y
    def do_move(self, e): self.root.geometry(f"+{self.root.winfo_x()+(e.x-self.x)}+{self.root.winfo_y()+(e.y-self.y)}")
    def start_resize(self, e): self.start_w, self.start_h = self.root.winfo_width(), self.root.winfo_height(); self.mouse_x, self.mouse_y = e.x_root, e.y_root
    def do_resize(self, e):
        nw, nh = max(260, self.start_w+(e.x_root-self.mouse_x)), max(200, self.start_h+(e.y_root-self.mouse_y))
        self.root.geometry(f"{nw}x{nh}")
        for cb in self.task_frame.winfo_children():
            if isinstance(cb, tk.Checkbutton): cb.configure(wraplength=nw-60)

if __name__ == "__main__":
    root = tk.Tk(); app = PoELfinalHelper(root); root.mainloop()