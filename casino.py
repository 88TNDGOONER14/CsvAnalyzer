import random
import customtkinter as ctk
import main


class Roulette(main.BaseFrame):
    def select_place(self, num):
        self.currentPlace = num
        match self.currentPlace:
            case 101: self.gameCurrentPlace.configure(text="Выбраная позиция: Первая дюжина")
            case 102: self.gameCurrentPlace.configure(text="Выбраная позиция: Вторая дюжина")
            case 103: self.gameCurrentPlace.configure(text="Выбраная позиция: Третья дюжина")

            case 201: self.gameCurrentPlace.configure(text="Выбраная позиция: 1-18")
            case 202: self.gameCurrentPlace.configure(text="Выбраная позиция: Четные")
            case 203: self.gameCurrentPlace.configure(text="Выбраная позиция: Красные")
            case 204: self.gameCurrentPlace.configure(text="Выбраная позиция: Черные")
            case 205: self.gameCurrentPlace.configure(text="Выбраная позиция: Нечетные")
            case 206: self.gameCurrentPlace.configure(text="Выбраная позиция: 19-36")
            case _: self.gameCurrentPlace.configure(text=f"Выбраная позиция: {self.currentPlace}")

    def check_win(self, win_num, win_color):
        match self.currentPlace:
            case 101: return 3 if 1 <= win_num <= 12 else 0
            case 102: return 3 if 13 <= win_num <= 24 else 0
            case 103: return 3 if 25 <= win_num <= 36 else 0

            case 201: return 2 if 1 <= win_num <= 18 else 0
            case 202: return 2 if win_num != 0 and win_num % 2 == 0 else 0
            case 203: return 2 if win_color == "red" else 0
            case 204: return 2 if win_color == "black" else 0
            case 205: return 2 if win_num % 2 == 1 else 0
            case 206: return 2 if 19 <= win_num <= 36 else 0

            case _: return 36 if self.currentPlace == win_num else 0

    def choiceWinLabel(self):
        try:
            bet = float(self.gamePriceEntry.get().replace(",", "."))
            if bet <= 0:
                self.resultLabel.configure(text="Ставка должна быть > 0", text_color="#FF5555")
                return
        except ValueError:
            self.resultLabel.configure(text="Введите сумму ставки!", text_color="#FF5555")
            return

        if bet > self.get_balance():
            self.resultLabel.configure(text="Недостаточно средств!", text_color="#FF5555")
            return

        if self.lastWin is not None:
            old_label, old_color = self.wheelLabels[self.lastWin]
            old_label.configure(fg_color=old_color, text_color="white")

        winNum = random.randint(0, 36)
        self.lastWin = winNum

        label, color = self.wheelLabels[winNum]
        label.configure(fg_color="#FFD700", text_color="black")

        multiplier = self.check_win(winNum, color)
        color_ru = "Зеленое" if winNum == 0 else ("Красное" if color == "red" else "Черное")

        if multiplier > 0:
            profit = bet * (multiplier - 1)
            self.update_balance(profit)
            self.resultLabel.configure(
                text=f"Выпало: {winNum} ({color_ru})\nВыигрыш: +{profit:.0f}",
                text_color="#4ADE80"
            )
        else:
            self.update_balance(-bet)
            self.resultLabel.configure(
                text=f"Выпало: {winNum} ({color_ru})\nПроигрыш: -{bet:.0f}",
                text_color="#FF5555"
            )

        return winNum

    def __init__(self, master, get_balance, update_balance, **kwargs):
        super().__init__(master, textLabel="Рулетка", setpady=(5, 10), setpadx=(10, 10), **kwargs)
        self.get_balance = get_balance
        self.update_balance = update_balance

        self.contentFrame.rowconfigure(0, weight=1)
        self.contentFrame.rowconfigure(1, weight=0)
        self.contentFrame.columnconfigure(0, weight=1)
        self.contentFrame.columnconfigure(1, weight=0)
        self.contentFrame.grid_propagate(False)

        self.currentPlace = 0
        self.lastWin = None

        WHEELTABLE = {
            0: [(0, "green")],
            1: [
                (1, "red"), (4, "black"), (7, "red"), (10, "black"),
                (13, "black"), (16, "red"), (19, "red"), (22, "black"),
                (25, "red"), (28, "black"), (31, "black"), (34, "red")
            ],
            2: [
                (2, "black"), (5, "red"), (8, "black"), (11, "black"),
                (14, "red"), (17, "black"), (20, "black"), (23, "red"),
                (26, "black"), (29, "black"), (32, "red"), (35, "black")
            ],
            3: [
                (3, "red"), (6, "black"), (9, "red"), (12, "red"),
                (15, "black"), (18, "red"), (21, "red"), (24, "black"),
                (27, "red"), (30, "red"), (33, "black"), (36, "red")
            ]
        }

        WHEELSEQUENCE = [
            (0, "#008000"), (32, "red"), (15, "black"), (19, "red"), (4, "black"),
            (21, "red"), (2, "black"), (25, "red"), (17, "black"), (34, "red"),
            (6, "black"), (27, "red"), (13, "black"), (36, "red"), (11, "black"),
            (30, "red"), (8, "black"), (23, "red"), (10, "black"), (5, "red"),
            (24, "black"), (16, "red"), (33, "black"), (1, "red"), (20, "black"),
            (14, "red"), (31, "black"), (9, "red"), (22, "black"), (18, "red"),
            (29, "black"), (7, "red"), (28, "black"), (12, "red"), (35, "black"),
            (3, "red"), (26, "black")
        ]

        # region Графика рулетки

        WHEELVIS = [
                                                            (0, 7),
                                            (1, 5), (1, 6), (1, 7), (1, 8), (1, 9),
                     (2, 2), (2, 3), (2, 4),                                        (2, 10), (2, 11), (2, 12),
                (3, 1),                                                                                     (3, 13),
                (4, 1),                                                                                     (4, 13),
        (5, 0),                                                                                                     (5, 14),
        (6, 0),                                                                                                     (6, 14),
        (7, 0),                                                                                                     (7, 14),
                (8, 1),                                                                                     (8, 13),
                (9, 1),                                                                                     (9, 13),
                    (10, 2), (10, 3), (10, 4),                                     (10, 10), (10, 11), (10, 12),
                                            (11, 5), (11, 6), (11, 7), (11, 8), (11, 9)
        ]
        WHEELCORDS = [
            (0, 7), (1, 7), (1, 8), (1, 9), (2, 10), (2, 11), (2, 12), (3, 13), (4, 13),
            (5, 14), (6, 14), (7, 14), (8, 13), (9, 13), (10, 12), (10, 11), (10, 10),
            (11, 9), (11, 8), (11, 7), (11, 6), (11, 5), (10, 4), (10, 3), (10, 2),
            (9, 1), (8, 1), (7, 0), (6, 0), (5, 0), (4, 1), (3, 1), (2, 2), (2, 3),
            (2, 4), (1, 5), (1, 6),
        ]

        spinFrame = ctk.CTkFrame(self.contentFrame)
        spinFrame.grid_configure(row=0, column=0, columnspan=2, sticky="nsew")
        spinFrame.grid_propagate(False)

        self.wheelLabels = {}
        for (row, col), (num, color) in zip(WHEELCORDS, WHEELSEQUENCE):
            label = ctk.CTkLabel(
                spinFrame,
                text=str(num),
                fg_color=color,
                text_color="white",
                corner_radius=6,
                font=("Arial", 14, "bold")
            )
            label.grid_configure(row=row, column=col, padx=5, pady=5, sticky="nsew")
            spinFrame.columnconfigure(col, weight=1, uniform="oval_col")
            spinFrame.rowconfigure(row, weight=1, uniform="oval_row")

            self.wheelLabels[num] = (label, color)

        self.resultLabel = ctk.CTkLabel(
            spinFrame,
            text="Выберите позицию\nи сделайте ставку",
            font=("Arial", 18, "bold"),
            wraplength=240
        )
        self.resultLabel.grid_configure(row=3, column=3, rowspan=6, columnspan=9, sticky="nsew")
        # endregion

        # region Выбор позиции ставки
        pointFrame = main.BaseFrame(self.contentFrame, textLabel="Позиция ставки", setpadx=(0, 10), setpady=(10, 0))
        pointFrame.grid_configure(row=1, column=0, sticky="nsew")

        innerPointFrame = ctk.CTkFrame(pointFrame.contentFrame, fg_color="transparent")
        innerPointFrame.grid(row=0, column=0, sticky="nsew")
        innerPointFrame.grid_columnconfigure(tuple(range(13)), weight=1, uniform="col")
        innerPointFrame.grid_rowconfigure((0, 1, 2), weight=1, uniform="row")

        zero_Button = ctk.CTkButton(
            innerPointFrame,
            text="0",
            fg_color="#008000",
            width=24,
            command=lambda: self.select_place(0)
        )
        zero_Button.grid(row=0, column=0, rowspan=3, padx=2, pady=2, sticky="nsew")

        for i in (1, 2, 3):
            for index, (num, color) in enumerate(WHEELTABLE[i]):
                placeButton = ctk.CTkButton(
                    innerPointFrame,
                    text=str(num),
                    fg_color=color,
                    width=24,
                    command=lambda n=num: self.select_place(n)
                )
                placeButton.grid(row=i - 1, column=index + 1, padx=2, pady=2, sticky="nsew")

        SECONDARYBUTTONS = [(1, "Первая дюжина", 101), (5, "Вторая дюжина", 102), (9, "Третья дюжина", 103)]
        for column, name, code in SECONDARYBUTTONS:
            placeButton = ctk.CTkButton(innerPointFrame, command=lambda code=code: self.select_place(code), text=name, width=24)
            placeButton.grid_configure(row=3, column=column, padx=2, pady=2, sticky="nsew", columnspan=4)

        THIRDBUTTONS = [
            (1, "1-18", 201), (3, "Четные", 202), (5, "Красное", 203),
            (7, "Черное", 204), (9, "Нечетные", 205), (11, "19-36", 206)
        ]
        for column, name, code in THIRDBUTTONS:
            placeButton = ctk.CTkButton(
                innerPointFrame,
                command=lambda code=code: self.select_place(code),
                text=name,
                width=24,
                fg_color="red" if column == 5 else ("black" if column == 7 else "#008000")
            )
            placeButton.grid_configure(row=4, column=column, padx=2, pady=2, sticky="nsew", columnspan=2)
        # endregion

        # region Управление
        gameSets = main.BaseFrame(self.contentFrame, textLabel="Параметры игры", setpady=(10, 0))
        gameSets.grid_configure(row=1, column=1, sticky="nsew")
        gameSets.contentFrame.rowconfigure((0, 1), weight=1)
        gameSets.contentFrame.columnconfigure((0, 1), weight=1, uniform="sets_col")
        gameSets.contentFrame.grid_propagate(False)

        gamePriceLabel = ctk.CTkLabel(gameSets.contentFrame, text="Сумма ставки:")
        gamePriceLabel.grid_configure(row=0, column=0, pady=10, padx=(5, 2), sticky="e")

        self.gamePriceEntry = ctk.CTkEntry(gameSets.contentFrame, placeholder_text="Ставка", width=90)
        self.gamePriceEntry.grid_configure(row=0, column=1, pady=10, padx=(2, 5), sticky="w")

        self.gameCurrentPlace = ctk.CTkLabel(
            gameSets.contentFrame,
            text=f"Выбраная позиция: {self.currentPlace}",
            wraplength=180
        )
        self.gameCurrentPlace.grid_configure(row=1, column=0, pady=10, columnspan=2, sticky="ew")

        gamePlayButton = ctk.CTkButton(gameSets.contentFrame, text="Играть", command=self.choiceWinLabel)
        gamePlayButton.grid_configure(row=2, column=0, columnspan=2, sticky="ew", padx=5, pady=(0, 5))
        # endregion


class Slots(main.BaseFrame):
    def spin_slots(self):
        try:
            bet = float(self.slotPriceEntry.get().replace(",", "."))
            if bet <= 0:
                self.slotResultLabel.configure(text="Ставка должна быть > 0", text_color="#FF5555")
                return
        except ValueError:
            self.slotResultLabel.configure(text="Введите сумму ставки!", text_color="#FF5555")
            return

        if bet > self.get_balance():
            self.slotResultLabel.configure(text="Недостаточно средств!", text_color="#FF5555")
            return

        SYMBOLS = ["A", "K", "Q", "J", "7"]
        rolled = [random.choice(SYMBOLS) for _ in range(3)]

        for slot_lbl, sym in zip(self.slotLabels, rolled):
            slot_lbl.configure(text=sym, text_color="#FFD700" if sym == "7" else "white")

        unique_count = len(set(rolled))
        if unique_count == 1:
            multiplier = 15 if rolled[0] == "7" else 10
            profit = bet * (multiplier - 1)
            self.update_balance(profit)
            self.slotResultLabel.configure(text=f"Джекпот (x{multiplier})! +{profit:.0f}", text_color="#4ADE80")
        elif unique_count == 2:
            profit = bet * 1
            self.update_balance(profit)
            self.slotResultLabel.configure(text=f"Совпадение (x2)! +{profit:.0f}", text_color="#4ADE80")
        else:
            self.update_balance(-bet)
            self.slotResultLabel.configure(text=f"Не повезло: -{bet:.0f}", text_color="#FF5555")

    def __init__(self, master, get_balance, update_balance, **kwargs):
        super().__init__(master, textLabel="Однорукий бандит", setpady=(5, 10), setpadx=(0, 10), **kwargs)
        self.get_balance = get_balance
        self.update_balance = update_balance

        self.contentFrame.rowconfigure(0, weight=1)
        self.contentFrame.rowconfigure(1, weight=0)
        self.contentFrame.columnconfigure(0, weight=1)
        self.contentFrame.grid_propagate(False)

        # region Барабаны слотов
        reelsFrame = ctk.CTkFrame(self.contentFrame)
        reelsFrame.grid_configure(row=0, column=0, sticky="nsew")
        reelsFrame.rowconfigure(0, weight=1)
        reelsFrame.columnconfigure((0, 1, 2), weight=1, uniform="slot_col")
        reelsFrame.grid_propagate(False)

        self.slotLabels = []
        for col in range(3):
            lbl = ctk.CTkLabel(
                reelsFrame,
                text="7",
                fg_color="#1E1E1E",
                text_color="#FFD700",
                corner_radius=10,
                font=("Arial", 54, "bold")
            )
            lbl.grid_configure(row=0, column=col, padx=10, pady=20, sticky="nsew")
            self.slotLabels.append(lbl)
        # endregion

        # region Управление слотами
        slotSets = main.BaseFrame(self.contentFrame, textLabel="Параметры игры", setpady=(10, 0))
        slotSets.grid_configure(row=1, column=0, sticky="nsew")
        slotSets.contentFrame.rowconfigure((0, 1, 2), weight=1, uniform="ssets_row")
        slotSets.contentFrame.columnconfigure((0, 1), weight=1, uniform="ssets_col")
        slotSets.contentFrame.grid_propagate(False)

        slotPriceLabel = ctk.CTkLabel(slotSets.contentFrame, text="Сумма ставки:")
        slotPriceLabel.grid_configure(row=0, column=0, pady=5, sticky="e", padx=(0, 10))

        self.slotPriceEntry = ctk.CTkEntry(slotSets.contentFrame, placeholder_text="Ставка", width=100)
        self.slotPriceEntry.grid_configure(row=0, column=1, pady=5, sticky="w", padx=(10, 0))

        self.slotResultLabel = ctk.CTkLabel(
            slotSets.contentFrame,
            text="Сделайте ставку",
            font=("Arial", 16, "bold"),
            wraplength=250
        )
        self.slotResultLabel.grid_configure(row=1, column=0, columnspan=2, pady=5, sticky="nsew")

        slotPlayButton = ctk.CTkButton(slotSets.contentFrame, text="Крутить", command=self.spin_slots)
        slotPlayButton.grid_configure(row=2, column=0, columnspan=2, sticky="ew", padx=10)
        # endregion


class CasinoTab(ctk.CTkFrame):
    def get_balance(self):
        return self.balance

    def update_balance(self, delta):
        self.balance += delta
        self.balanceLabel.configure(text=f"Баланс: {self.balance:.0f} ₽")

    def reset_balance(self):
        self.balance = 1000.0
        self.balanceLabel.configure(text=f"Баланс: {self.balance:.0f} ₽")

    def __init__(self, master):
        super().__init__(master=master)
        self.balance = 1000.0

        self.grid_columnconfigure(0, weight=2, uniform="tab_col")
        self.grid_columnconfigure(1, weight=1, uniform="tab_col")
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1, uniform="tab_row")

        # Верхняя панель общего баланса
        topBar = ctk.CTkFrame(self)
        topBar.grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=(10, 5))
        topBar.grid_columnconfigure(0, weight=1)
        topBar.grid_propagate(False)
        topBar.configure(height=44)

        self.balanceLabel = ctk.CTkLabel(
            topBar,
            text=f"Баланс: {self.balance:.0f} ₽",
            font=("Arial", 18, "bold")
        )
        self.balanceLabel.grid(row=0, column=0, padx=15, pady=8, sticky="w")

        resetButton = ctk.CTkButton(
            topBar,
            text="Сбросить (1000 ₽)",
            width=140,
            command=self.reset_balance
        )
        resetButton.grid(row=0, column=1, padx=15, pady=8, sticky="e")

        # Игры
        roulette = Roulette(self, get_balance=self.get_balance, update_balance=self.update_balance)
        roulette.grid(row=1, column=0, sticky="nsew")

        slots = Slots(self, get_balance=self.get_balance, update_balance=self.update_balance)
        slots.grid(row=1, column=1, sticky="nsew")


if __name__ == '__main__':
    app = ctk.CTk()
    app.geometry("1280x720")
    app.grid_columnconfigure(0, weight=1)
    app.grid_rowconfigure(0, weight=1)

    casinoTab = CasinoTab(app)
    casinoTab.grid(row=0, column=0, sticky="nsew")
    app.mainloop()
