import base64
import json
import os
import tkinter as tk
from tkinter import ttk


DEFAULT_GUIDE_B64 = "44CQ56ys5LiA56ug77ya542F55y85a6I5pyb44CRDQril48g57WV5pyb5bKp54GY77ya5q665q275biM5ouJ5YWL6YCy5Z+ODQril48g5pqu5YWJ5rW354GY77ya6Lip6bueIC0+IOeCmeeGsem5veayvCAo5omT56C05LiJ5YCL6bOl6JuLKQ0K4pePIOa1t+a9ruWcsOeptO+8mui4qem7niAtPiDlm57mmq7lhYnmtbfngZggLT4g5rW35r2u5a2k5bO2DQril48g5rW35r2u5a2k5bO277ya5q666YW35a+S5LmL5L2/5ou/6Yar6Jel566xICjlm57ln47poJjot5HpgJ/msLQpDQril48g5rC06IGy5LmL5re177ya5q665q275rex5re15beo6J+5ICjlpKnos6bpu54pDQril48g56aB6Z2I5LmL542E5LiL5bGk77ya5a6M5oiQ6L+35a6u6Kmm54WJ4pGgDQril48g56aB6Z2I5LmL542E5LiK5bGk77ya5q665q275YW4542E6ZW35biD6a2v5ZyW5pavDQril48g6a2F5b2x6Ii55aKT77ya5om+5LiN5ruF5LmL54GrIC0+IOauuuiyu+eIvuiIuemVtyAo5aSp6LOm6bueKQ0K4pePIOaAqOW/v+S5i+eqn+a3seiZle+8muaTiuauuuiOq+iWh+WFkiAo6YCy56ys5LqM56ugKQ0KDQrjgJDnrKzkuoznq6DvvJrmo67mnpfnh5/lnLDjgJENCuKXjyDnjbjnqbTvvJrmrrrmrbvnmb3oibLlt6jnjbggKOmgmOesrOS6jOaUr+awtCkNCuKXjyDnvarlrb3kuYvmrr/nrKzkuozlsaTvvJrlrozmiJDoqabnhYnikaEgLT4g5ou/5a+255+zDQril48g6Z2c6KyQ6Zm15aKT77ya5a6M5oiQ6Kmm54WJ4pGiIC0+IOaLv+m7g+mHkeS5i+aJiyAo5aSp6LOm6bueKQ0K4pePIOilv+mDqOWvhuael++8muauuuW3qOibm+S5i+avjSAtPiDmrrrpmL/nibnlipvpmorplbcgKOWkqeizpum7nikNCuKXjyDnm5zos4rku7vli5nvvJrmrrrmiJbluavpmL/ojonpm4Uv5YWL6Zu36aCTL+atkOWFiyAo5aSp6LOm542O5Yu1KQ0K4pePIOa/leWcsO+8muauuuatkOWFiyAtPiDnp7vpmaTmqLnmoLkgLT4g55Om54i+5bui5aKfDQril48g5YyX6YOo5a+G5p6X77ya6Lip6bueIC0+IOeAkeW4g+a0nueptCAo5ou/6LeR6YCf5bel6JedKQ0K4pePIOWPpOmHkeWtl+WhlO+8muaTiuauuueTpueIvui2hemdiCAo6YCy56ys5LiJ56ugKQ0KDQrjgJDnrKzkuInnq6DvvJrolqnmgannh5/lnLDjgJENCuKXjyDngavokazloLTvvJrlrozmiJDoqabnhYnikaMgLT4g5pOK5pWX5rS+6JKC5ou/5omL6ZCyICjpmLLnpqblt6Xol50pDQril48g5LiL5rC06YGT77ya5pS26ZuGIDMg5YCL5Y2K6Lqr5YOPICjlpKnos6bpu54pDQril48g5biC6ZuG5Zyw5bi277ya6buR55+z6Zm15a+i5a6M5oiQ6Kmm54WJ4pGkICjlhYPntKDmlLvmk4rlt6Xol50pDQril48g5r+A5oiw5buj5aC077ya5ou/57Wy5bi257ea6Lu4IC0+IOS4jeacvea1t+a4r+aLv+S6nuehq+mFuA0K4pePIOaXpeiAgOelnuauv++8muiIh+mBlOaLieWwjeipseaLv+eFieeNhOS5i+eyiSAo54Gr5YK35bel6JedKQ0K4pePIOaciOW9seelnuauv++8muaTiumAgOa0vuiSguaLv+elnuWhlOS5i+mRsCAo6Zu75YK35bel6JedKQ0K4pePIOeah+WutuiKseWcku+8muWujOaIkOippueFieKRpSAtPiDmi7/lhajog73lipvlt6Xol50NCuKXjyDlnJbmm7jppKjvvJrmib7lm5vlvLXmm7jpoIEgKOino+mOluWvtuefs+izvOiytykNCuKXjyDloZTpoILvvJrmk4rmrrrnpZ7kuLsgKOmAsuesrOWbm+eroCkNCg0K44CQ56ys5Zub56ug77ya57Wx5rK76ICF5LmL5q6/44CRDQril48g5Lm+5YeF5rmW5bK477ya5pOK5q6656aP54i+ICjmi7/ntIXml5cpDQril48g5ryG6buR56Sm5Z2R77ya6YeL5pS+6L+q6Jmb55Ge54m557K+56WeICjlpKnos6bpu54pDQril48g5rC05pm256Sm6ISI77ya6Lip6bueICjmi7/lhrDlgrflt6Xol50pDQril48g5bKh5aeG55qE5aCh5aOY77ya5pOK5q665bKh5aeG5ou/5oak5oCS5LmL55y8ICjpgKPnt5rlt6Xol50pDQril48g5aSn56u25oqA5aC077ya5pOK5q665b635ouJ57Si5ou/5oW+5pyb5LmL55y8ICjmj5Lmp73lt6Xol50pDQril48g54246IW577ya5pOK5q665rS+6JKCICjlhYPntKDmipfmgKflt6Xol50pDQril48g6IKy6Z2I5LmL5a6k77ya5q665b6355GeL+mmrOmbt+iRm+e+hS/olpvmnJcNCuKXjyDpu5HpnYjmoLjlv4PvvJrmk4rmrrrppqzmi4nlh7EgKOmAsuesrOS6lOeroCkNCg0K44CQ56ys5LqU56ug77ya55uj5a6I6auY5aGU44CRDQril48g6Y6u5aOT5Zyw5bi277ya5ou/5o6i5ris5qOSIC0+IOauuuWIpOWumOWNoeaWr+iSguWFi+aWrw0K4pePIOeEoee9quS5i+WupO+8muaTiuauuuiBluWul+iIh+WWhA0K4pePIOiRrOmqqOemruWggu+8muaLv+e0lOa3qOS5i+WNsCAo5aSp6LOm6bueL+W3peiXnSkNCuKXjyDogZbnianplpPvvJrmi7/pvYrkuInlgIvogZbniakgKOWkqeizpum7nikNCuKXjyDogZbloILlsYvpoILvvJrmk4rmrrrlpYfloZTlvJcgKOaKl+aApyAtMzAlKQ0KDQrjgJDnrKzlha3nq6DvvJrnjYXnnLzlrojmnJsgKOmHjei/lCnjgJENCuKXjyDntZXmnJvlsqnngZjvvJrlhajmuIXlnJYgKOino+mOluiOieiOieWFqOWvtuefsykNCuKXjyDngpnnhrHpub3msrzvvJrmk4rmrrrmi5zmgaXlpbPnjosgKOaLv+W+geacjeS5i+ecvCkNCuKXjyDljaHpra/loKHlo5jvvJrmk4rmrrrlnJblhYvnkarlk4ggKOWkqeizpum7ni/lt6Xol50pDQril48g56aB6Z2I5LmL542E77ya5a6M5oiQ6Kmm54WJ4pGmIC0+IOauuuiWnOaclw0K4pePIOeBveiuiuWzveiwt++8muaTiuauuuiJvuiyneaLieaWryAo5aSp6LOm6bueKQ0K4pePIOa/leWcsO+8muaTiuauuuWCgOWEoeWls+eOi+eRnuaWr+aLieiWqSAo5aSp6LOm6bueKQ0K4pePIOe1leacm+eDveWhlO+8mum7nueBq+mAgem7keaXlyAo5bel6JedKQ0K4pePIOa1t+a0i+eOi+W6p++8muaTiuauuua1t+a0i+eOiyAo6YCy56ys5LiD56ugKQ0KDQrjgJDnrKzkuIPnq6DvvJrmqYvloqnnh5/lnLDjgJENCuKXjyDpnZzorJDpmbXlopPvvJrlrozmiJDoqabnhYnikacgLT4g5ou/6aas6Zu36JGb576F55qE5Zyw5ZyWDQril48g572q5a295LmL5q6/77ya5pS+5YWl5Zyw5ZyW6YCy5pu45oi/IC0+IOauuummrOmbt+iRm+e+heaLv+avkua2sg0K4pePIOe9quWtveS5i+auv+esrOS6jOWxpO+8muWujOaIkOippueFieKRqA0K4pePIOe1leacm+S5i+W3ou+8muaTiuauuuiRm+mtr+aWr+WvhyAo5aSp6LOm6bueKQ0K4pePIOmpmumtguaouea0nu+8muaKkyA3IOmau+ieoueBq+ifsg0K4pePIOWgpOmBk++8muaLv+Wlh+Wkj+aLieS5i+aYnyAo5aSp6LOm6bueL+W3peiXnSkNCuKXjyDoib7niL7ljaHojonkuYvntrLvvJrmk4rmrrroib7niL7ljaHojokgKOmAsuesrOWFq+eroCkNCg0K44CQ56ys5YWr56ug77ya6Jap5oGp54ef5ZywICjph43ov5Qp44CRDQril48g5b6355Ge55qE6IWQ5YyW5rGg77ya5pOK5q665b6355GeDQril48g55Sm6YaS5aWH6bue77ya5pOK5q665omY54i+5pu8ICjlpKnos6bpu54pDQril48g57On5YSy6Zec5Y+j77ya5pOK5q665Y+k6Z2I6LuN5ZyYICjlpKnos6bpu54pDQril48g5pel6ICA56We5q6/77ya5pOK5q666Ku456We5pmo5pumICjml6XogIDkuYvnn7Mv5bel6JedKQ0K4pePIOaciOiAgOelnuauv++8muaTiuauuuiruOelnum7g+aYjyAo5pyI5b2x5LmL55+zL+W3peiXnSkNCuKXjyDlpKfmtbTloLTvvJrlrozmiJDoqabnhYnikakgKOW3peiXnSkNCuKXjyDmgZDmh7zkuYvmsrzvvJrmk4rmrrrkvIrmnpwgKOWkqeizpum7nikNCuKXjyDlpKnlo4fvvJrmk4rmrrrml6XogIDoiIfmnIjlvbHpm5nnpZ4gKOmAsuesrOS5neeroCkNCg0K44CQ56ys5Lmd56ug77ya57Wx5rK76ICF5LmL5q6/ICjph43ov5Qp44CRDQril48g55Om5pav5aCk6YeM6I2S5ryg77ya5om+6aKo5pq05LmL5YiDICjlt6Xol50pDQril48g5rK46aiw5rmW5rOK77ya5q665beo6Jyl5ou/6Jyl5q+SICjlt6Xol50pDQril48g5rKZ54CR5rWB5Z2R77ya5pOK5q665aSP5Y2h6I6J5aWz56WeICjlpKnos6bpu54pDQril48g6Zqn6YGT6YG66Leh77ya5a6M5oiQ6Kmm54WJ4pGqICjlt6Xol50pDQril48g6aK26aKo56We5q6/77ya5pOK5q665Y2h5rSb57+wICjlpKnos6bpu54pDQril48g54WJ5rK55bug77ya5q666Im+6YGU5bCH6LuN5ou/5p+l54i+5qOu5LmL57KJDQril48g6buR6Z2I5LmL5qC477ya5pOK5q665aKu6YGT5LiJ5beo6aCtICjpgLLnrKzljYHnq6ApDQoNCuOAkOesrOWNgeeroO+8muWlp+eRnuS6nueahOeivOmgreOAkQ0K4pePIOiBluWgguWxi+mggu+8muaVkeePreaBqQ0K4pePIOiRrOmqqOemruWggu+8muWujOaIkOippueFieKRqyAo5aSp6LOm6bueL+W3peiXnSkNCuKXjyDpjq7lo5PlnLDluLbvvJrmk4rmrrrojIPlsLzpgZQgKOWkqeizpum7nikNCuKXjyDopLvngIbkuYvlrqTvvJrmk4rmrrrkvIrniL7ojonmlq8gKOe0lOa3qOS5i+adli/lt6Xol50pDQril48g56Wt5aOH77ya5pOK5q665aWH5aGU5byXICjmipfmgKflho0gLTMwJSkNCuKAuyDntYLnq6Dmj5DphpLvvJrmiZMgL3Bhc3NpdmVzIOeiuuiqjSAyNCDpu57lpKnos6bmmK/lkKbmi7/pvYrvvIENCg=="


class PoELfinalHelper:
    def __init__(self, root):
        self.root = root
        self.root.title("POE HELPER")

        self.checked_states = {}
        self.alpha_val = 0.92
        self.guide_font_size = 10
        self.settings_collapsed = False
        self.width = 420
        self.height = 760

        self.config_file = "poe_config.json"
        self.data_file = self._resolve_data_file()

        self.load_data()
        self.load_config()

        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)
        self.root.configure(bg="#0f141b")
        self.root.geometry(f"{self.width}x{self.height}")
        self.root.attributes("-alpha", self.alpha_val)

        self.setup_ui()

    def _resolve_data_file(self):
        return "攻略路線.txt"

    def _write_default_guide_file(self):
        with open(self.data_file, "wb") as f:
            f.write(base64.b64decode(DEFAULT_GUIDE_B64))

    def load_data(self):
        if not os.path.exists(self.data_file):
            self._write_default_guide_file()

        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
        except (OSError, UnicodeDecodeError):
            self._write_default_guide_file()
            with open(self.data_file, "r", encoding="utf-8") as f:
                lines = f.readlines()

        self.act_data = {}
        current_act = "未分類"
        self.act_data[current_act] = []

        for raw in lines:
            line = raw.strip()
            if not line:
                continue

            if (line.startswith("[") and line.endswith("]")) or (line.startswith("【") and line.endswith("】")):
                current_act = line[1:-1].strip() or "未命名章節"
                if current_act not in self.act_data:
                    self.act_data[current_act] = []
                continue

            self.act_data.setdefault(current_act, []).append(line)

        self.act_data = {k: v for k, v in self.act_data.items() if v}
        if not self.act_data:
            self.act_data = {"未分類": ["攻略內容是空的"]}

        self.acts = list(self.act_data.keys())
        self.current_act_idx = 0

    def load_config(self):
        if not os.path.exists(self.config_file):
            return

        with open(self.config_file, "r", encoding="utf-8") as f:
            conf = json.load(f)

        self.current_act_idx = conf.get("last_act", 0)
        if self.current_act_idx >= len(self.acts):
            self.current_act_idx = 0

        self.checked_states = conf.get("checked", {})
        self.alpha_val = conf.get("alpha", 0.92)
        self.guide_font_size = conf.get("guide_font_size", 10)
        self.settings_collapsed = conf.get("settings_collapsed", False)
        self.width = conf.get("width", 420)
        self.height = conf.get("height", 760)

    def save_config(self):
        conf = {
            "last_act": self.current_act_idx,
            "checked": self.checked_states,
            "alpha": self.alpha_val,
            "guide_font_size": self.guide_font_size,
            "settings_collapsed": self.settings_collapsed,
            "width": self.root.winfo_width(),
            "height": self.root.winfo_height(),
        }
        with open(self.config_file, "w", encoding="utf-8") as f:
            json.dump(conf, f, ensure_ascii=False, indent=2)

    def setup_ui(self):
        self._setup_styles()

        header = tk.Frame(self.root, bg="#16202c", cursor="fleur", height=42)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        header.bind("<Button-1>", self.start_move)
        header.bind("<B1-Motion>", self.do_move)

        title = tk.Label(
            header,
            text="POE HELPER",
            fg="#eaf2ff",
            bg="#16202c",
            font=("Microsoft JhengHei", 11, "bold"),
        )
        title.pack(side=tk.LEFT, padx=12)
        title.bind("<Button-1>", self.start_move)
        title.bind("<B1-Motion>", self.do_move)

        close_btn = tk.Button(
            header,
            text="✕",
            command=self.root.quit,
            bg="#16202c",
            fg="#ff8080",
            bd=0,
            activebackground="#233041",
            activeforeground="#ffb3b3",
            font=("Segoe UI", 11, "bold"),
            padx=10,
        )
        close_btn.pack(side=tk.RIGHT, padx=4, pady=4)

        control_card = tk.Frame(self.root, bg="#1b2735", padx=10, pady=9)
        control_card.pack(fill=tk.X, padx=10, pady=(10, 8))
        control_card.grid_columnconfigure(0, weight=1)

        self.settings_header = tk.Frame(control_card, bg="#1b2735")
        self.settings_header.grid(row=0, column=0, sticky="ew")
        self.settings_header.grid_columnconfigure(0, weight=1)

        tk.Label(
            self.settings_header,
            text="設定",
            fg="#eaf2ff",
            bg="#1b2735",
            font=("Microsoft JhengHei", 10, "bold"),
        ).grid(row=0, column=0, sticky="w")

        self.settings_toggle_btn = tk.Button(
            self.settings_header,
            text="收合",
            command=self.toggle_settings_panel,
            bg="#233041",
            fg="#eaf2ff",
            activebackground="#31455d",
            activeforeground="#ffffff",
            bd=0,
            padx=8,
            pady=2,
            font=("Microsoft JhengHei", 9),
        )
        self.settings_toggle_btn.grid(row=0, column=1, sticky="e")

        self.settings_body = tk.Frame(control_card, bg="#1b2735")
        self.settings_body.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.settings_body.grid_columnconfigure(1, weight=1)

        tk.Label(
            self.settings_body,
            text="透明度",
            fg="#c8d5e6",
            bg="#1b2735",
            font=("Microsoft JhengHei", 9),
        ).grid(row=0, column=0, sticky="w", padx=(0, 8), pady=2)

        self.alpha_scale = tk.Scale(
            self.settings_body,
            from_=0.35,
            to=1.0,
            resolution=0.05,
            orient=tk.HORIZONTAL,
            command=self.change_alpha,
            bg="#1b2735",
            fg="#eaf2ff",
            troughcolor="#31455d",
            highlightthickness=0,
            length=220,
            showvalue=0,
            bd=0,
        )
        self.alpha_scale.set(self.alpha_val)
        self.alpha_scale.grid(row=0, column=1, sticky="ew", pady=2)

        self.alpha_value_label = tk.Label(
            self.settings_body,
            text=f"{int(self.alpha_val * 100)}%",
            fg="#c8d5e6",
            bg="#1b2735",
            font=("Consolas", 9, "bold"),
        )
        self.alpha_value_label.grid(row=0, column=2, sticky="e", padx=(8, 0), pady=2)

        tk.Label(
            self.settings_body,
            text="字體大小",
            fg="#c8d5e6",
            bg="#1b2735",
            font=("Microsoft JhengHei", 9),
        ).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=2)

        self.font_scale = tk.Scale(
            self.settings_body,
            from_=10,
            to=30,
            resolution=1,
            orient=tk.HORIZONTAL,
            command=self.change_guide_font_size,
            bg="#1b2735",
            fg="#eaf2ff",
            troughcolor="#31455d",
            highlightthickness=0,
            length=220,
            showvalue=0,
            bd=0,
        )
        self.font_scale.set(self.guide_font_size)
        self.font_scale.grid(row=1, column=1, sticky="ew", pady=2)

        self.font_value_label = tk.Label(
            self.settings_body,
            text=f"{self.guide_font_size}px",
            fg="#c8d5e6",
            bg="#1b2735",
            font=("Consolas", 9, "bold"),
        )
        self.font_value_label.grid(row=1, column=2, sticky="e", padx=(8, 0), pady=2)

        if self.settings_collapsed:
            self.settings_body.grid_remove()
            self.settings_toggle_btn.config(text="展開")

        nav_card = tk.Frame(self.root, bg="#1b2735", padx=8, pady=8)
        nav_card.pack(fill=tk.X, padx=10, pady=(0, 8))
        nav = tk.Frame(nav_card, bg="#1b2735")
        nav.pack(fill=tk.X)

        tk.Button(
            nav,
            text="◀",
            command=self.prev_act,
            bg="#233041",
            fg="#eaf2ff",
            activebackground="#31455d",
            activeforeground="#ffffff",
            bd=0,
            width=3,
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.LEFT)

        self.act_label = tk.Label(
            nav,
            text="",
            fg="#ffd87a",
            bg="#1b2735",
            font=("Microsoft JhengHei", 12, "bold"),
        )
        self.act_label.pack(side=tk.LEFT, expand=True)

        tk.Button(
            nav,
            text="▶",
            command=self.next_act,
            bg="#233041",
            fg="#eaf2ff",
            activebackground="#31455d",
            activeforeground="#ffffff",
            bd=0,
            width=3,
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.RIGHT)

        container = tk.Frame(self.root, bg="#1b2735", padx=8, pady=8)
        container.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.canvas = tk.Canvas(container, bg="#131b24", highlightthickness=0, bd=0)
        self.scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.task_frame = tk.Frame(self.canvas, bg="#131b24")

        self.task_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas_window = self.canvas.create_window((0, 0), window=self.task_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(self.canvas_window, width=e.width))

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)

        self.grip = tk.Label(
            self.root,
            text="◢",
            fg="#ffd87a",
            bg="#16202c",
            cursor="size_nw_se",
            font=("Segoe UI", 13, "bold"),
        )
        self.grip.place(relx=1.0, rely=1.0, anchor="se")
        self.grip.bind("<Button-1>", self.start_resize)
        self.grip.bind("<B1-Motion>", self.do_resize)

        self.root.bind_all("<F10>", self.toggle_visible)

        self._update_act_header()
        self.refresh_tasks()

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Vertical.TScrollbar",
            background="#243244",
            troughcolor="#10161f",
            bordercolor="#10161f",
            arrowcolor="#9fb4cb",
        )

    def change_alpha(self, val):
        self.alpha_val = float(val)
        self.alpha_value_label.config(text=f"{int(self.alpha_val * 100)}%")
        self.root.attributes("-alpha", self.alpha_val)
        self.save_config()

    def change_guide_font_size(self, val):
        self.guide_font_size = int(float(val))
        self.font_value_label.config(text=f"{self.guide_font_size}px")
        self._apply_task_item_style()
        self.save_config()

    def toggle_settings_panel(self):
        self.settings_collapsed = not self.settings_collapsed
        if self.settings_collapsed:
            self.settings_body.grid_remove()
            self.settings_toggle_btn.config(text="展開")
        else:
            self.settings_body.grid()
            self.settings_toggle_btn.config(text="收合")
        self.save_config()

    def on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def refresh_tasks(self):
        for w in self.task_frame.winfo_children():
            w.destroy()

        act = self.acts[self.current_act_idx]
        wrap_len = max(220, self.root.winfo_width() - 90)

        for task in self.act_data.get(act, []):
            key = f"{act}_{task}"
            var = tk.BooleanVar(value=bool(self.checked_states.get(key)))

            cb = tk.Checkbutton(
                self.task_frame,
                text=task,
                variable=var,
                command=lambda k=key, v=var: self.on_check(k, v),
                bg="#131b24",
                fg="#d5dfeb",
                activebackground="#131b24",
                activeforeground="#ffffff",
                selectcolor="#25364a",
                font=("Microsoft JhengHei", self.guide_font_size),
                wraplength=wrap_len,
                anchor="w",
                justify="left",
                relief="flat",
                padx=8,
                pady=5,
                bd=0,
                highlightthickness=0,
            )
            cb.pack(anchor="nw", fill="x", pady=2, padx=6)

        self._update_progress()

    def _apply_task_item_style(self):
        wrap_len = max(220, self.root.winfo_width() - 90)
        for cb in self.task_frame.winfo_children():
            if isinstance(cb, tk.Checkbutton):
                cb.configure(
                    font=("Microsoft JhengHei", self.guide_font_size),
                    wraplength=wrap_len,
                )

    def _update_progress(self):
        act = self.acts[self.current_act_idx]
        tasks = self.act_data.get(act, [])
        total = len(tasks)
        done = sum(1 for task in tasks if self.checked_states.get(f"{act}_{task}"))
        self._update_act_header(done, total)

    def _update_act_header(self, done=None, total=None):
        act = self.acts[self.current_act_idx]
        if done is None or total is None:
            tasks = self.act_data.get(act, [])
            total = len(tasks)
            done = sum(1 for task in tasks if self.checked_states.get(f"{act}_{task}"))
        self.act_label.config(text=f"{act} {done}/{total}")

    def on_check(self, key, var):
        self.checked_states[key] = var.get()
        self._update_progress()
        self.save_config()

    def next_act(self):
        self.current_act_idx = (self.current_act_idx + 1) % len(self.acts)
        self._update_act_header()
        self.refresh_tasks()
        self.save_config()

    def prev_act(self):
        self.current_act_idx = (self.current_act_idx - 1) % len(self.acts)
        self._update_act_header()
        self.refresh_tasks()
        self.save_config()

    def toggle_visible(self, _event=None):
        visible = self.root.attributes("-alpha") > 0
        self.root.attributes("-alpha", 0.0 if visible else self.alpha_val)

    def start_move(self, e):
        self.x, self.y = e.x, e.y

    def do_move(self, e):
        self.root.geometry(f"+{self.root.winfo_x() + (e.x - self.x)}+{self.root.winfo_y() + (e.y - self.y)}")

    def start_resize(self, e):
        self.start_w, self.start_h = self.root.winfo_width(), self.root.winfo_height()
        self.mouse_x, self.mouse_y = e.x_root, e.y_root

    def do_resize(self, e):
        new_w = max(300, self.start_w + (e.x_root - self.mouse_x))
        new_h = max(320, self.start_h + (e.y_root - self.mouse_y))
        self.root.geometry(f"{new_w}x{new_h}")

        self._apply_task_item_style()


if __name__ == "__main__":
    root = tk.Tk()
    app = PoELfinalHelper(root)
    root.mainloop()
