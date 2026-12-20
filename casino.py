import random
from idlelib.tree import wheel_event

import customtkinter as ctk
import main
from PIL import Image

class Roulette(main.BaseFrame):

    def select_place(self, num):
        self.currentPlace = num
        match self.currentPlace:
            case 101: self.gameCurrentPlace.configure(text=f"Выбраная позиция: Первая дюжина")
            case 102: self.gameCurrentPlace.configure(text=f"Выбраная позиция: Вторая дюжина")
            case 103: self.gameCurrentPlace.configure(text=f"Выбраная позиция: Третья дюжина")

            case 201: self.gameCurrentPlace.configure(text=f"Выбраная позиция: 1-18")
            case 202: self.gameCurrentPlace.configure(text=f"Выбраная позиция: Четные")
            case 203: self.gameCurrentPlace.configure(text=f"Выбраная позиция: Красные")
            case 204: self.gameCurrentPlace.configure(text=f"Выбраная позиция: Черные")
            case 205: self.gameCurrentPlace.configure(text=f"Выбраная позиция: Нечетные")
            case 206: self.gameCurrentPlace.configure(text=f"Выбраная позиция: 19-36")
            case _: self.gameCurrentPlace.configure(text=f"Выбраная позиция: {self.currentPlace}")

    def __init__(self, master, **kwargs):
        super().__init__(master, textLabel = "Рулетка" ,setpady=(10, 10), setpadx=(10, 10), **kwargs)
        self.contentFrame.rowconfigure(0, weight=1)
        self.contentFrame.columnconfigure(0, weight=1)
        self.currentPlace = 0
        winLabel: int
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
            (0, 7), (1, 7), (1, 8), (1, 9), (2, 10), (2, 11), (2, 12), (3, 13), (4, 13), (5, 14), (6, 14), (7, 14), (8, 13), (9, 13), (10, 12), (10, 11), (10, 10), (11, 9), (11, 8), (11, 7), (11, 6), (11, 5), (10, 4), (10, 3), (10, 2), (9, 1), (8, 1), (7, 0), (6, 0), (5, 0), (4, 1), (3, 1), (2, 2), (2, 3), (2, 4), (1, 5), (1, 6),
        ]

        spinFrame = ctk.CTkFrame(self.contentFrame)
        spinFrame.grid_configure(row = 0, column = 0, columnspan= 2, sticky="nsew")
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
            print(self.wheelLabels[num])


        # region Выбор позиции ставки
        pointFrame = main.BaseFrame(self.contentFrame, textLabel="Позция ставки", setpadx=(0, 10), setpady=(10,0))
        pointFrame.grid_configure(row = 1, column=0, sticky="nsew")

        innerPointFrame = ctk.CTkFrame(pointFrame.contentFrame, fg_color="transparent")
        innerPointFrame.grid(row=0, column=0, sticky="nsew")
        innerPointFrame.grid_columnconfigure(tuple(range(13)), weight=1, uniform="col")
        innerPointFrame.grid_rowconfigure((0, 1, 2), weight=1, uniform="row")

        zero_Button = ctk.CTkButton(
            innerPointFrame,
            text="0",
            fg_color="#008000",
            width=30,
            command=lambda: self.select_place(0)
        )
        zero_Button.grid(row=0, column=0, rowspan=3, padx=2, pady=2, sticky="nsew")

        for i in (1, 2, 3):
            for index, (num, color) in enumerate(WHEELTABLE[i]):
                placeButton = ctk.CTkButton(
                    innerPointFrame,
                    text=str(num),
                    fg_color=color,
                    width=30,
                    command=lambda n=num: self.select_place(n)
                )
                placeButton.grid(row=i - 1, column=index + 1, padx=2, pady=2, sticky="nsew")

        SECONDARYBUTTONS = [(1, "Первая дюжина", 101), (5, "Вторая дюжина", 102), (9, "Третья дюжина", 103)]

        for column, name, code in SECONDARYBUTTONS:
            placeButton = ctk.CTkButton(innerPointFrame, command=lambda code=code: self.select_place(code), text = name)
            placeButton.grid_configure(row=3, column=column, padx=2, pady=2, sticky="nsew", columnspan=4)

        THIRDBUTTONS = [(1, "1-18", 201), (3, "Четные", 202), (5, "Красное", 203), (7, "Черное", 204), (9, "Нечетные", 205), (11, "19-36", 206)]
        for column, name, code in THIRDBUTTONS:
            placeButton = ctk.CTkButton(innerPointFrame, command=lambda code=code: self.select_place(code), text = name, fg_color= "red" if column == 5 else("black" if column == 7 else "#008000"))
            placeButton.grid_configure(row=4, column=column, padx=2, pady=2, sticky="nsew", columnspan=2)

        # region Управление
        gameSets = main.BaseFrame(self.contentFrame, textLabel="Параметры игры", setpady=(10,0))
        gameSets.grid_configure(row = 1, column=1, sticky="nsew")
        gameSets.contentFrame.rowconfigure((0,1), weight=1)

        gamePriceLabel = ctk.CTkLabel(gameSets.contentFrame, text = "Сумма ставки:")
        gamePriceLabel.grid_configure(row = 0, column = 0, pady=10)

        gamePriceEntry = ctk.CTkEntry(gameSets.contentFrame, placeholder_text="Ставка")
        gamePriceEntry.grid_configure(row = 0, column = 1, pady=10)

        self.gameCurrentPlace = ctk.CTkLabel(gameSets.contentFrame, text=f"Выбраная позиция: {self.currentPlace}")
        self.gameCurrentPlace.grid_configure(row = 1, column = 0, pady=10, columnspan=2, sticky="ew")

        gamePlayButton = ctk.CTkButton(gameSets.contentFrame, text = "Играть", command=self.choiceWinLabel)
        gamePlayButton.grid_configure(row = 2, column = 0, columnspan=2, sticky="ew")

    def choiceWinLabel(self):
        if self.lastWin is not None:
            old_label, old_color = self.wheelLabels[self.lastWin]
            old_label.configure(fg_color=old_color, text_color="white")

        winNum = random.randint(0, 36)
        self.lastWin = winNum

        label, color = self.wheelLabels[winNum]
        label.configure(fg_color="#FFD700", text_color="black")

        if self.currentPlace == winNum:
            print("111")

        return winNum

        # endregion

class Slots(main.BaseFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, textLabel = "Однорукий бандит", setpady=(10, 10), setpadx=(0, 10), **kwargs)

class CasinoTab(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master=master)
        self.grid_columnconfigure((0,1), weight=1)
        self.grid_rowconfigure(0, weight=1)
        roulette = Roulette(self,)
        roulette.grid(row = 0, column = 0)
        slots = Slots(self, )
        slots.grid(row=0, column=1)

if __name__ == '__main__':
    app = ctk.CTk()
    app.geometry("1280x720")
    app.grid_columnconfigure(0, weight=1)
    app.grid_rowconfigure(0, weight=1)

    casinoTab = CasinoTab(app)
    casinoTab.grid(row=0, column=0, sticky="nsew")
    app.mainloop()