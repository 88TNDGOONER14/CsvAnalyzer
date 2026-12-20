import customtkinter as ctk
import pandas as pd
from tkinter import filedialog
from datetime import datetime
import matplotlib.figure as mpl
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")
FACE_COLOR: str
TEXT_COLOR: str
ACCENT_COLOR: str

if ctk.get_appearance_mode() == "Dark":
    CURRENT_THEME = ctk.get_appearance_mode()
    FACE_COLOR = "#333333"
    TEXT_COLOR = "#fff"
    ACCENT_COLOR = "gray"

elif ctk.get_appearance_mode() == "Light":
    CURRENT_THEME = ctk.get_appearance_mode()
    FACE_COLOR = "#CFCFCF"
    TEXT_COLOR = "#000"
    ACCENT_COLOR = "#BABABA"

class BaseFrame(ctk.CTkFrame):
    def __init__(self, master, textLabel, setpady=(0, 0), setpadx=(0, 0), **kwargs):
        super().__init__(master=master, corner_radius=10, **kwargs)
        label = ctk.CTkLabel(self, text=textLabel, fg_color=ACCENT_COLOR, corner_radius=10)

        label.grid_configure(column=0, row=0, sticky="ew", pady=(5,5), padx=(5,5), )
        self.grid_configure(sticky="nsew", pady=setpady, padx=setpadx)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        self.contentFrame = ctk.CTkFrame(self, fg_color='transparent')
        self.contentFrame.grid_configure(row=1, column=0, pady=(0, 5), padx = 5)
        self.contentFrame.columnconfigure(0, weight=1)
        self.contentFrame.grid_configure(sticky="nsew")

import casino

class CsvWorker:
    def __init__(self, path="data.csv"):
        self.load(path)

    def load(self, path):
        if not os.path.exists(path):
            df = pd.DataFrame(columns=["date", "category", "price", "about"])
            df.to_csv(path, index=False)

        self.current_path = path
        self.Data = pd.read_csv(path)
        self.recalculate()

    def recalculate(self):
        if self.Data.empty:
            self.avrN = self.medN = self.maxN = self.minN = self.sumN = 0
        else:
            self.avrN = round(self.Data['price'].mean())
            self.medN = round(self.Data['price'].median())
            self.maxN = round(self.Data['price'].max())
            self.minN = round(self.Data['price'].min())
            self.sumN = round(self.Data['price'].sum())


csv = CsvWorker()


class TableFrame(BaseFrame):
    def __init__(self, master):
        super().__init__(master=master, textLabel="Таблица данных", setpadx=(10, 10), setpady=(10, 10))
        contentFrame = ctk.CTkFrame(self, fg_color="transparent")
        contentFrame.grid(row=1, column=0, sticky="nsew", padx=8, pady=(0, 8))
        contentFrame.grid_columnconfigure(0, weight=1)
        contentFrame.grid_rowconfigure(0, weight=0)
        contentFrame.grid_rowconfigure(1, weight=1)

        tableLabelFrame = ctk.CTkFrame(contentFrame, fg_color="transparent")
        tableLabelFrame.grid(row=0, column=0, sticky="ew", padx=(0, 16))

        tableDataFrame = ctk.CTkScrollableFrame(contentFrame, fg_color="transparent")
        tableDataFrame.grid(row=1, column=0, sticky="nsew", pady=(4, 0))

        TableNames = ["Дата", "Категория", "Стоимость", "За что"]
        col_minsizes = [95, 110, 80, 220]

        for col_idx, (item, min_w) in enumerate(zip(TableNames, col_minsizes)):
            tableLabelFrame.grid_columnconfigure(col_idx, weight=1, minsize=min_w)
            tableDataFrame.grid_columnconfigure(col_idx, weight=1, minsize=min_w)

            label = ctk.CTkLabel(tableLabelFrame, text=item, font=("Arial", 13, "bold"))
            label.grid(row=0, column=col_idx, sticky="ew", padx=4, pady=4)

        for n, (_, row) in enumerate(csv.Data.iterrows()):
            date_label = ctk.CTkLabel(tableDataFrame, text=row['date'])
            date_label.grid(row=n, column=0, sticky="ew", padx=4, pady=2)

            cat_label = ctk.CTkLabel(tableDataFrame, text=row['category'])
            cat_label.grid(row=n, column=1, sticky="ew", padx=4, pady=2)

            price_label = ctk.CTkLabel(tableDataFrame, text=row['price'])
            price_label.grid(row=n, column=2, sticky="ew", padx=4, pady=2)

            about_label = ctk.CTkLabel(tableDataFrame, text=row['about'])
            about_label.grid(row=n, column=3, sticky="ew", padx=4, pady=2)


class MathFrame(BaseFrame):
    def __init__(self, master):
        super().__init__(master=master, textLabel="Статистика по таблице", setpadx=(10, 10), setpady=(0, 10))
        self.contentFrame.grid_configure(padx=10)
        mathParse = [
            ["Средняя стоимость траты:", csv.avrN],
            ["Медиана всех трат:", csv.medN],
            ["Максимальная стоимость разовой траты:", csv.maxN],
            ["Минимальная стоимость разовой траты:", csv.minN],
            ["Сумма всех затрат", csv.sumN]
        ]
        for row_idx, (title, val) in enumerate(mathParse):
            name = ctk.CTkLabel(self.contentFrame, text=title, anchor="w", font=("Arial", 16, "bold"))
            name.grid(row=row_idx, column=0, sticky="ew", padx=5, pady=2)

            count = ctk.CTkLabel(self.contentFrame, text=str(val), anchor="e", font=("Arial", 16, "bold"))
            count.grid(row=row_idx, column=1, sticky="ew", padx=5, pady=2)


class DiagramFrame(BaseFrame):
    def __init__(self, master):
        super().__init__(master=master, textLabel="Диаграмма расходов по категориям", setpadx=(0, 10), setpady=(10, 10))
        fig = mpl.Figure(figsize=(5, 4), dpi=100, facecolor=FACE_COLOR)
        ax = fig.add_subplot(111)
        ax.set_facecolor(FACE_COLOR)
        if csv.Data.empty:
            ax.text(0.5, 0.5, "Нет данных", color=TEXT_COLOR, fontsize=16, ha="center", va="center")
            ax.axis("off")
        elif (csv.Data["price"] < 0).any() or (csv.Data["price"]).sum() == 0:
            ax.text(0.5, 0.5, "Некорректные данные таблицы значений", color=TEXT_COLOR, fontsize=16, ha="center", va="center")
            ax.axis("off")
        else:
            grouped_data = csv.Data.groupby("category")["price"].sum()
            ax.pie(
                grouped_data.values,
                labels=grouped_data.index,
                autopct="%1.1f%%",
                startangle=90,
                textprops={"color": TEXT_COLOR, "fontsize": 11}
            )

        ax.set_title(color=TEXT_COLOR, fontsize=14, pad=10, label=None)

        canvas = FigureCanvasTkAgg(fig, master=self.contentFrame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)


class TableActions(BaseFrame):
    def __init__(self, master):
        super().__init__(master=master, textLabel="Действия с таблицей", setpady=(0, 10), setpadx=(0, 10))
        self.contentFrame.columnconfigure(0, weight=1)

        for i in range(3):
            self.contentFrame.rowconfigure(i, weight=1)

        btn_load = ctk.CTkButton(self.contentFrame, text="Загрузить таблицу", command=self.open_file)
        btn_load.grid(row=0, column=0, pady=5)

        btn_save = ctk.CTkButton(self.contentFrame, text="Сохранить", command=self.save_file)
        btn_save.grid(row=1, column=0, pady=5)

        btn_export = ctk.CTkButton(self.contentFrame, text="Экспортировать", command=self.export_file)
        btn_export.grid(row=2, column=0, pady=5)

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if path:
            csv.load(path)
            tabview = self.master.master.master

            tab1 = tabview.tab("Анализ таблицы")
            for widget in tab1.winfo_children():
                widget.destroy()
            MainTab(master=tab1).pack(fill="both", expand=True)

            tab2 = tabview.tab("Редактирование таблицы")
            for widget in tab2.winfo_children():
                widget.destroy()
            SecondTab(master=tab2).pack(fill="both", expand=True)

    def save_file(self):
        csv.Data.to_csv(csv.current_path, index=False)

    def export_file(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV файл", "*.csv")]
        )
        if path:
            csv.Data.to_csv(path, index=False)

class MainTab(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master=master)
        self.grid_configure(sticky="nsew")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=2)
        self.rowconfigure(0, weight=2)

        tableFrame = TableFrame(master=self)
        tableFrame.grid_configure(column=0, row=0, columnspan=2, sticky="nsew")

        mathFrame = MathFrame(master=self)
        mathFrame.grid_configure(column=0, row=1, sticky="nsew")

        tableActions = TableActions(master=self)
        tableActions.grid_configure(column=1, row=1, sticky="nsew")

        diagramFrame = DiagramFrame(master=self)
        diagramFrame.grid_configure(column=2, row=0, rowspan=2, sticky="nsew")


class SecondTab(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master=master)
        self.pack_propagate(False)

        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=(14, 30), pady=(10, 0))

        for title in ["Дата", "Категория", "Стоимость", "За что"]:
            ctk.CTkLabel(header_frame, text=title, font=("Arial", 13, "bold")).pack(side="left", expand=True, fill="x", padx=2)
        ctk.CTkLabel(header_frame, text="Удалить", font=("Arial", 13, "bold"), width=55).pack(side="left", padx=2)

        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=10, pady=5)

        self.rows = []

        for _, row in csv.Data.iterrows():
            self.add_row(row['date'], row['category'], row['price'], row['about'])

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkButton(btn_frame, text="+ Добавить строку", command=self.add_empty_row).pack(side="left")
        ctk.CTkButton(btn_frame, text="Применить изменения", fg_color="#2e8b57", hover_color="#226b42", command=self.apply).pack(side="right")

    def add_empty_row(self):
        today = datetime.now().strftime("%d.%m.%Y")
        self.add_row(d=today)

    def add_row(self, d="", c="", p="", a=""):
        row_frame = ctk.CTkFrame(self.scroll, fg_color="transparent")
        row_frame.pack(fill="x", pady=2)

        e1 = ctk.CTkEntry(row_frame)
        e1.insert(0, str(d))
        e1.bind("<KeyRelease>", self.format_date)
        e1.pack(side="left", expand=True, fill="x", padx=2)

        e2 = ctk.CTkEntry(row_frame)
        e2.insert(0, str(c))
        e2.pack(side="left", expand=True, fill="x", padx=2)

        e3 = ctk.CTkEntry(row_frame)
        e3.insert(0, str(p))
        e3.bind("<KeyRelease>", self.format_price)
        e3.pack(side="left", expand=True, fill="x", padx=2)

        e4 = ctk.CTkEntry(row_frame)
        e4.insert(0, str(a))
        e4.pack(side="left", expand=True, fill="x", padx=2)

        item = [row_frame, e1, e2, e3, e4]
        btn = ctk.CTkButton(row_frame, text="X", width=45, fg_color="#c93b3b", hover_color="#992929", command=lambda: self.del_row(row_frame, item))
        btn.pack(side="left", padx=2)

        self.rows.append(item)

    def del_row(self, frame, item):
        frame.destroy()
        self.rows.remove(item)

    def apply(self):
        data = []
        for _, e1, e2, e3, e4 in self.rows:
            try:
                price_val = float(e3.get().replace(",", ".") or 0)
            except ValueError:
                price_val = 0.0
            data.append([e1.get(), e2.get() or "Без категории", price_val, e4.get()])

        csv.Data = pd.DataFrame(data, columns=["date", "category", "price", "about"])
        csv.recalculate()

        tab1 = self.master.master.tab("Анализ таблицы")
        for w in tab1.winfo_children():
            w.destroy()
        MainTab(master=tab1).pack(fill="both", expand=True)

    def is_valid_date(self, date_str) -> bool:
        try:
            datetime.strptime(date_str.strip(), "%d.%m.%Y")
            return True
        except ValueError:
            return False

    def format_date(self, event):
        entry = event.widget.master
        digits = "".join(c for c in entry.get() if c.isdigit())[:8]

        res = digits[:2]
        if len(digits) >= 2:
            res += "." + digits[2:4]
        if len(digits) >= 4:
            res += "." + digits[4:8]

        entry.delete(0, "end")
        entry.insert(0, res)

        if len(res) == 10:
            if self.is_valid_date(res):
                entry.configure(border_color=["#979DA2", "#565B5E"])
            else:
                entry.configure(border_color="#ff4d4d")

    def format_price(self, event):
        entry = event.widget.master
        val_str = entry.get().replace(",", ".").strip()

        try:
            if float(val_str) > 0:
                entry.configure(border_color=["#979DA2", "#565B5E"])
            else:
                entry.configure(border_color="#ff4d4d")
        except ValueError:
            entry.configure(border_color="#ff4d4d")


class TabView(ctk.CTkTabview):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.add("Анализ таблицы")
        self.add("Редактирование таблицы")
        self.add("Казино")

        MainTab(master=self.tab("Анализ таблицы")).pack(fill="both", expand=True)
        SecondTab(master=self.tab("Редактирование таблицы")).pack(fill="both", expand=True)
        casino.CasinoTab(master = self.tab("Казино")).pack(fill="both", expand=True)

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.tab_view = TabView(master=self)
        self.tab_view.grid_configure(row=0, column=0, sticky="nsew")
        self.grid_columnconfigure(0, weight=1)
        self.title("Анализатор")
        self.geometry("1280x720")
        self.rowconfigure(0, weight=1)
        self.mainloop()

if __name__ == '__main__':
    app = App()