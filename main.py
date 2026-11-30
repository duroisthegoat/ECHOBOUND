import tkinter as tk
from tkinter import messagebox
import random
import json
import os

# ============================================================
# ECHOBOUND
# A creature collecting and turn-based RPG
# Complete single-file edition
# ============================================================

# -------------------- SETTINGS --------------------

WIDTH = 1000
HEIGHT = 720
SAVE_FILE = "echobound_save.json"

BG = "#101827"
PANEL = "#1c2b40"
LIGHT = "#293d55"
TEXT = "#edf4ff"
MUTED = "#9aadc3"
GOLD = "#f6c65b"
GREEN = "#65d98a"
RED = "#f16b75"
BLUE = "#5daef5"

ELEMENTS = {
    "Fire": "#ff795e",
    "Water": "#5daef5",
    "Nature": "#79cf83",
    "Electric": "#f5d45c",
    "Shadow": "#b18ce8"
}

ADVANTAGES = {
    "Fire": "Nature",
    "Water": "Fire",
    "Nature": "Water",
    "Electric": "Water",
    "Shadow": "Electric"
}

# -------------------- CREATURE DATABASE --------------------

CREATURES = {
    "Pyrix": {
        "type": "Fire", "hp": 95, "atk": 85,
        "def": 55, "spd": 100,
        "description": "A fiery fox with an explosive personality.",
        "moves": [
            ("Ember Bite", 20, "Fire"),
            ("Quick Strike", 16, "Normal"),
            ("Inferno Burst", 34, "Fire"),
            ("Flame Recovery", 0, "Heal")
        ],
        "sprite": [
            "...RRR...",
            "..RBBBR..",
            ".RRBBBRR.",
            ".RBBBBBR.",
            "..RBBBR..",
            "...RRR...",
            "..R...R..",
            ".R.....R."
        ]
    },
    "Aquava": {
        "type": "Water", "hp": 130, "atk": 65,
        "def": 90, "spd": 55,
        "description": "An ancient guardian protected by ocean currents.",
        "moves": [
            ("Water Jet", 21, "Water"),
            ("Shell Bash", 17, "Normal"),
            ("Tidal Crush", 35, "Water"),
            ("Healing Rain", 0, "Heal")
        ],
        "sprite": [
            "...BBB...",
            "..BBBBB..",
            ".BBWWBBB.",
            ".BBBBBBB.",
            "BBBBBBBBB",
            ".BBBBBBB.",
            "..BBBBB..",
            "...BBB..."
        ]
    },
    "Thornhorn": {
        "type": "Nature", "hp": 110, "atk": 75,
        "def": 75, "spd": 70,
        "description": "A forest beast connected to ancient roots.",
        "moves": [
            ("Leaf Blade", 21, "Nature"),
            ("Horn Charge", 17, "Normal"),
            ("Root Snare", 31, "Nature"),
            ("Nature's Gift", 0, "Heal")
        ],
        "sprite": [
            "...G.G...",
            "..GGGGG..",
            ".G.GGG.G.",
            "..GGGGG..",
            ".GGGGGGG.",
            "..GGGGG..",
            ".G.G.G.G.",
            "G.......G"
        ]
    },
    "Voltik": {
        "type": "Electric", "hp": 85, "atk": 95,
        "def": 45, "spd": 115,
        "description": "A lightning-fast predator that thrives in storms.",
        "moves": [
            ("Spark", 20, "Electric"),
            ("Claw Rush", 17, "Normal"),
            ("Thunderstrike", 36, "Electric"),
            ("Static Charge", 0, "Heal")
        ],
        "sprite": [
            "....Y....",
            "...YYY...",
            "..YBBBY..",
            ".YYBBBY Y".replace(" ", ""),
            "..YBBBY..",
            "...YYY...",
            "..Y...Y..",
            ".Y.....Y."
        ]
    },
    "Shadowfang": {
        "type": "Shadow", "hp": 125, "atk": 90,
        "def": 65, "spd": 75,
        "description": "A mysterious predator from forgotten lands.",
        "moves": [
            ("Dark Claw", 22, "Shadow"),
            ("Bite", 18, "Normal"),
            ("Void Blast", 36, "Shadow"),
            ("Dark Recovery", 0, "Heal")
        ],
        "sprite": [
            "....P....",
            "...PPP...",
            "..PBBBP..",
            ".PPBBBP..",
            ".PBBBBBP.",
            "..PPPPP..",
            "...PPP...",
            "..P...P.."
        ]
    },
    "Emberling": {
        "type": "Fire", "hp": 75, "atk": 65,
        "def": 45, "spd": 85,
        "description": "A young creature with an untamed flame.",
        "moves": [
            ("Ember", 16, "Fire"),
            ("Scratch", 13, "Normal"),
            ("Fireball", 27, "Fire"),
            ("Warmth", 0, "Heal")
        ],
        "sprite": [
            "....R....",
            "...RRR...",
            "..RBBBR..",
            ".RBBBBBR.",
            "..RBBBR..",
            "...RRR...",
            "..R...R.."
        ]
    },
    "Mossback": {
        "type": "Nature", "hp": 115, "atk": 60,
        "def": 85, "spd": 40,
        "description": "A sturdy creature living beneath ancient trees.",
        "moves": [
            ("Vine Whip", 18, "Nature"),
            ("Body Slam", 15, "Normal"),
            ("Earth Root", 28, "Nature"),
            ("Regrowth", 0, "Heal")
        ],
        "sprite": [
            "...G.G...",
            "..GGGGG..",
            ".GGBBBGG.",
            "GGGBBBGGG",
            ".GGGGGGG.",
            "..GGGGG..",
            "..G...G.."
        ]
    },
    "Stormwing": {
        "type": "Electric", "hp": 90, "atk": 80,
        "def": 55, "spd": 95,
        "description": "A bird that rides the currents of the sky.",
        "moves": [
            ("Lightning Peck", 20, "Electric"),
            ("Wing Attack", 16, "Normal"),
            ("Storm Call", 30, "Electric"),
            ("Static Heal", 0, "Heal")
        ],
        "sprite": [
            "...Y.Y...",
            "..YYYYY..",
            ".YYBBYY..",
            "..YYYYY..",
            "...YYY...",
            "..Y...Y..",
            ".Y.....Y."
        ]
    },
    "Duskmite": {
        "type": "Shadow", "hp": 95, "atk": 75,
        "def": 50, "spd": 90,
        "description": "A small creature emerging after sunset.",
        "moves": [
            ("Shadow Pulse", 19, "Shadow"),
            ("Claw", 15, "Normal"),
            ("Nightfall", 29, "Shadow"),
            ("Dark Mend", 0, "Heal")
        ],
        "sprite": [
            "....P....",
            "...PPP...",
            "..PBBBP..",
            ".PPBBBP..",
            "..PPPPP..",
            "...PPP...",
            "..P...P..",
            ".P.....P."
        ]
    }
}

LOCATIONS = [
    {"name": "Whispering Woods", "level": 1, "reward": 30},
    {"name": "Crystal Shore", "level": 3, "reward": 50},
    {"name": "Stormfall Ridge", "level": 5, "reward": 75},
    {"name": "Forgotten Ruins", "level": 7, "reward": 100}
]


# -------------------- GAME DATA --------------------

def make_creature(name, level=1):
    data = CREATURES[name]
    multiplier = 1 + (level - 1) * 0.10
    hp = int(data["hp"] * multiplier)

    return {
        "name": name,
        "level": level,
        "xp": 0,
        "hp": hp,
        "max_hp": hp,
        "atk": int(data["atk"] * multiplier),
        "def": int(data["def"] * multiplier),
        "spd": int(data["spd"] * multiplier)
    }


# ============================================================
# MAIN GAME CLASS
# ============================================================

class EchoBound:

    def __init__(self, root):
        self.root = root
        self.root.title("ECHOBOUND - The First Awakening")
        self.root.geometry(f"{WIDTH}x{HEIGHT}")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        self.player = None
        self.enemy = None
        self.wins = 0
        self.location = 0
        self.items = {"Potion": 3}
        self.boss_cleared = 0

        self.battle_active = False
        self.is_boss = False
        self.defending = False
        self.log = []

        self.load_game()
        self.show_screen()

    # ========================================================
    # SAVE AND LOAD
    # ========================================================

    def save_game(self):
        if not self.player:
            return

        data = {
            "player": self.player,
            "wins": self.wins,
            "location": self.location,
            "items": self.items,
            "boss_cleared": self.boss_cleared
        }

        try:
            with open(SAVE_FILE, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except (OSError, TypeError) as error:
            messagebox.showerror(
                "Save error",
                f"Your game could not be saved:\n{error}"
            )

    def load_game(self):
        if not os.path.exists(SAVE_FILE):
            return

        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            player = data["player"]
            team = player["team"]

            if not isinstance(team, list) or not team:
                return

            if len(team) > 6:
                return

            for creature in team:
                if creature["name"] not in CREATURES:
                    return

                for field in ("level", "xp", "hp", "max_hp",
                              "atk", "def", "spd"):
                    if not isinstance(creature[field], int):
                        return

                creature["hp"] = max(
                    0, min(creature["hp"], creature["max_hp"])
                )

            player["coins"] = max(0, int(player["coins"]))
            player["captures"] = max(0, int(player["captures"]))

            self.player = player
            self.wins = max(0, int(data.get("wins", 0)))
            self.location = max(
                0, min(3, int(data.get("location", 0)))
            )
            self.items = {
                "Potion": max(0, int(
                    data.get("items", {}).get("Potion", 3)
                ))
            }
            self.boss_cleared = max(
                0, int(data.get("boss_cleared", 0))
            )

        except (
            OSError, ValueError, TypeError,
            KeyError, AttributeError
        ):
            self.player = None

    # ========================================================
    # UI HELPERS
    # ========================================================

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def label(self, parent, text, size=12, colour=TEXT,
              bold=False, bg=None, wrap=650):

        return tk.Label(
            parent,
            text=text,
            font=(
                "Courier New",
                size,
                "bold" if bold else "normal"
            ),
            bg=bg if bg else parent.cget("bg"),
            fg=colour,
            wraplength=wrap,
            justify="left"
        )

    def button(self, parent, text, command,
               colour=LIGHT, width=24):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=colour,
            fg=TEXT,
            activebackground=GOLD,
            activeforeground=BG,
            relief="flat",
            font=("Courier New", 10, "bold"),
            cursor="hand2",
            width=width,
            pady=8
        )

    def header(self, title):
        frame = tk.Frame(self.root, bg=BG)
        frame.pack(fill="x", padx=25, pady=18)

        self.label(
            frame, "E C H O B O U N D",
            21, GOLD, True
        ).pack(side="left")

        self.label(
            frame, title.upper(),
            10, MUTED, True
        ).pack(side="right")

    def show_screen(self):
        if self.player:
            self.hub()
        else:
            self.title_screen()

    # ========================================================
    # PIXEL ART
    # ========================================================

    def draw_sprite(self, parent, name, size=6,
                    background=PANEL):

        canvas = tk.Canvas(
            parent,
            width=160,
            height=145,
            bg=background,
            highlightthickness=0
        )
        canvas.pack(pady=5)

        data = CREATURES[name]
        pattern = data["sprite"]

        palette = {
            ".": None,
            "B": data["type"] and ELEMENTS[data["type"]],
            "R": "#f5a38d",
            "Y": "#f8e38c",
            "G": "#b4e49a",
            "P": "#d5b5fa",
            "W": "#d9f3ff"
        }

        total_width = max(len(line) for line in pattern) * size
        start_x = (160 - total_width) // 2
        start_y = (145 - len(pattern) * size) // 2

        for row, line in enumerate(pattern):
            for col, char in enumerate(line):
                fill = palette.get(char)

                if fill:
                    x = start_x + col * size
                    y = start_y + row * size

                    canvas.create_rectangle(
                        x, y, x + size, y + size,
                        fill=fill, outline=fill
                    )

        # Eyes
        canvas.create_rectangle(
            start_x + 3 * size,
            start_y + 3 * size,
            start_x + 4 * size,
            start_y + 4 * size,
            fill="#172033", outline=""
        )

        canvas.create_rectangle(
            start_x + 6 * size,
            start_y + 3 * size,
            start_x + 7 * size,
            start_y + 4 * size,
            fill="#172033", outline=""
        )

        return canvas

    # ========================================================
    # TITLE SCREEN
    # ========================================================

    def title_screen(self):
        self.clear()

        frame = tk.Frame(self.root, bg=BG)
        frame.pack(expand=True)

        self.label(
            frame, "E C H O B O U N D",
            36, GOLD, True
        ).pack(pady=15)

        self.label(
            frame, "THE FIRST AWAKENING",
            13, BLUE, True
        ).pack()

        self.label(
            frame,
            "A world of forgotten creatures awaits.\n"
            "Discover them. Train them. Become their Keeper.",
            12, MUTED, wrap=600
        ).pack(pady=35)

        self.button(
            frame, "NEW ADVENTURE",
            self.starter_screen, GREEN, 30
        ).pack(pady=7)

        if self.player:
            self.button(
                frame, "CONTINUE ADVENTURE",
                self.hub, LIGHT, 30
            ).pack(pady=7)

        self.button(
            frame, "EXIT GAME",
            self.root.destroy, PANEL, 30
        ).pack(pady=7)

        self.label(
            frame, "Version 1.0 | The First Awakening",
            9, MUTED
        ).pack(pady=20)

    # ========================================================
    # STARTER SELECTION
    # ========================================================

    def starter_screen(self):
        if self.player:
            answer = messagebox.askyesno(
                "New adventure",
                "This will replace your existing save. Continue?"
            )

            if not answer:
                return

        self.clear()
        self.header("Choose your first Echo")

        self.label(
            self.root,
            "Four creatures. Four different fighting styles. "
            "Choose your companion.",
            11, MUTED
        ).pack(pady=5)

        frame = tk.Frame(self.root, bg=BG)
        frame.pack(expand=True)

        for index, name in enumerate(
            ["Pyrix", "Aquava", "Thornhorn", "Voltik"]
        ):
            data = CREATURES[name]

            card = tk.Frame(
                frame, bg=PANEL, padx=15, pady=10
            )

            card.grid(
                row=index // 2,
                column=index % 2,
                padx=12, pady=9
            )

            self.draw_sprite(card, name, 5)

            self.label(
                card, name, 16,
                ELEMENTS[data["type"]], True
            ).pack()

            self.label(
                card, data["type"].upper(),
                10, GOLD, True
            ).pack()

            self.label(
                card, data["description"],
                9, MUTED, wrap=290
            ).pack(pady=5)

            self.label(
                card,
                f"HP {data['hp']}  ATK {data['atk']}  "
                f"DEF {data['def']}  SPD {data['spd']}",
                9, TEXT
            ).pack(pady=5)

            self.button(
                card, "SELECT ECHO",
                lambda n=name: self.choose_starter(n),
                ELEMENTS[data["type"]], 23
            ).pack(pady=5)

    def choose_starter(self, name):
        self.player = {
            "name": "Keeper",
            "team": [make_creature(name)],
            "coins": 100,
            "captures": 0
        }

        self.wins = 0
        self.location = 0
        self.items = {"Potion": 3}
        self.boss_cleared = 0

        self.save_game()
        self.hub()

    # ========================================================
    # SANCTUARY
    # ========================================================

    def hub(self):
        self.clear()
        self.header("The Echo Sanctuary")

        top = tk.Frame(
            self.root, bg=PANEL, padx=15, pady=12
        )
        top.pack(fill="x", padx=25)

        self.label(
            top,
            f"COINS: {self.player['coins']}     "
            f"VICTORIES: {self.wins}     "
            f"POTIONS: {self.items['Potion']}     "
            f"TEAM: {len(self.player['team'])}/6",
            10, GOLD, True
        ).pack()

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=25, pady=18)

        left = tk.Frame(
            body, bg=PANEL, padx=15, pady=10
        )
        left.pack(
            side="left", fill="both", expand=True,
            padx=(0, 12)
        )

        active = self.player["team"][0]

        self.label(
            left, "YOUR ACTIVE ECHO",
            12, GOLD, True
        ).pack(pady=5)

        self.draw_sprite(left, active["name"], 7)

        self.label(
            left,
            f"{active['name']} | LEVEL {active['level']}",
            15, TEXT, True
        ).pack(pady=5)

        self.label(
            left,
            f"HP {active['hp']} / {active['max_hp']}",
            11, GREEN
        ).pack()

        self.label(
            left,
            f"XP {active['xp']} / {active['level'] * 100}",
            10, MUTED
        ).pack(pady=5)

        right = tk.Frame(body, bg=BG)
        right.pack(side="right", fill="both", expand=True)

        self.label(
            right, "EXPLORE THE WORLD",
            14, GOLD, True
        ).pack(pady=8)

        for i, area in enumerate(LOCATIONS):
            unlocked = self.wins >= i * 2

            if unlocked:
                text = (
                    f"{area['name']}  |  LEVEL {area['level']}+"
                )
                command = lambda n=i: self.explore(n)
                colour = LIGHT
            else:
                text = f"LOCKED - {area['name']}"
                command = lambda: None
                colour = "#263142"

            self.button(
                right, text, command, colour, 35
            ).pack(pady=4)

        self.label(
            right, "SANCTUARY",
            12, GOLD, True
        ).pack(pady=(15, 5))

        controls = tk.Frame(right, bg=BG)
        controls.pack()

        self.button(
            controls, "MY TEAM",
            self.team_screen
        ).grid(row=0, column=0, padx=4, pady=4)

        self.button(
            controls, "SHOP",
            self.shop
        ).grid(row=0, column=1, padx=4, pady=4)

        self.button(
            controls, "CODEX",
            self.codex
        ).grid(row=1, column=0, padx=4, pady=4)

        self.button(
            controls, "SAVE GAME",
            self.save_notify
        ).grid(row=1, column=1, padx=4, pady=4)

        self.button(
            right, "RETURN TO TITLE",
            self.title_screen, PANEL, 35
        ).pack(pady=12)

    def save_notify(self):
        self.save_game()
        messagebox.showinfo(
            "ECHOBOUND", "Your adventure has been saved!"
        )

    # ========================================================
    # EXPLORATION
    # ========================================================

    def explore(self, index):
        if self.wins < index * 2:
            return

        self.location = index
        self.start_battle(index)

    def start_battle(self, location):
        area = LOCATIONS[location]
        level = area["level"] + random.randint(0, 2)

        self.is_boss = (
            self.wins > 0
            and self.wins % 4 == 0
            and self.boss_cleared < self.wins
        )

        if self.is_boss:
            name = "Shadowfang"
            level += 2
        else:
            enemies = [
                "Emberling", "Mossback",
                "Stormwing", "Duskmite"
            ]

            if location >= 1:
                enemies.append("Shadowfang")

            if location == 3:
                enemies.extend(["Aquava", "Thornhorn"])

            name = random.choice(enemies)

        self.enemy = make_creature(name, level)

        if self.is_boss:
            for stat in ("max_hp", "atk", "def", "spd"):
                self.enemy[stat] = int(
                    self.enemy[stat] * 1.4
                )

            self.enemy["hp"] = self.enemy["max_hp"]

        self.battle_active = True
        self.defending = False

        self.log = [
            f"THE ANCIENT ECHO AWAKENS: {name}!"
            if self.is_boss
            else f"A wild {name} appeared!",
            "Choose your next action."
        ]

        self.battle_screen()

    # ========================================================
    # BATTLE SCREEN
    # ========================================================

    def hp_bar(self, canvas, x, y, width, hp, maximum):
        ratio = max(0, min(1, hp / maximum))

        canvas.create_rectangle(
            x, y, x + width, y + 12,
            fill="#101827", outline=""
        )

        colour = (
            GREEN if ratio > 0.5
            else GOLD if ratio > 0.25
            else RED
        )

        canvas.create_rectangle(
            x, y, x + width * ratio, y + 12,
            fill=colour, outline=""
        )

    def draw_battle_sprite(self, canvas, name, x, y):
        data = CREATURES[name]
        pattern = data["sprite"]
        size = 8

        palette = {
            ".": None,
            "B": ELEMENTS[data["type"]],
            "R": "#f5a38d",
            "Y": "#f8e38c",
            "G": "#b4e49a",
            "P": "#d5b5fa",
            "W": "#d9f3ff"
        }

        width = max(len(line) for line in pattern) * size
        start_x = x - width // 2

        for row, line in enumerate(pattern):
            for col, char in enumerate(line):
                fill = palette.get(char)

                if fill:
                    canvas.create_rectangle(
                        start_x + col * size,
                        y + row * size,
                        start_x + (col + 1) * size,
                        y + (row + 1) * size,
                        fill=fill, outline=fill
                    )

        canvas.create_rectangle(
            start_x + 3 * size, y + 3 * size,
            start_x + 4 * size, y + 4 * size,
            fill="#172033", outline=""
        )

        canvas.create_rectangle(
            start_x + 6 * size, y + 3 * size,
            start_x + 7 * size, y + 4 * size,
            fill="#172033", outline=""
        )

    def battle_screen(self):
        self.clear()

        title = (
            "BOSS ENCOUNTER"
            if self.is_boss else "Wild encounter"
        )

        self.header(title)

        active = self.player["team"][0]
        enemy = self.enemy

        arena = tk.Canvas(
            self.root,
            width=940,
            height=300,
            bg="#1b3445",
            highlightthickness=0
        )
        arena.pack(padx=25, pady=5)

        arena.create_rectangle(
            0, 205, 940, 300,
            fill="#305a46", outline=""
        )

        arena.create_rectangle(
            0, 260, 940, 300,
            fill="#244435", outline=""
        )

        for i in range(16):
            x = i * 60
            y = random.randint(190, 225)
            arena.create_rectangle(
                x, y, x + 20, 260,
                fill="#3c7250", outline=""
            )

        arena.create_text(
            470, 22,
            text=LOCATIONS[self.location]["name"],
            fill=GOLD,
            font=("Courier New", 14, "bold")
        )

        # Enemy status
        arena.create_rectangle(
            550, 45, 900, 135,
            fill=PANEL, outline="#59748c", width=2
        )

        arena.create_text(
            570, 63, anchor="w",
            text=f"{enemy['name']}  Lv.{enemy['level']}",
            fill=TEXT,
            font=("Courier New", 13, "bold")
        )

        arena.create_text(
            570, 89, anchor="w",
            text=f"HP: {enemy['hp']} / {enemy['max_hp']}",
            fill=TEXT,
            font=("Courier New", 10)
        )

        self.hp_bar(
            arena, 570, 105, 300,
            enemy["hp"], enemy["max_hp"]
        )

        self.draw_battle_sprite(
            arena, enemy["name"], 700, 140
        )

        # Player status
        arena.create_rectangle(
            30, 45, 370, 135,
            fill=PANEL, outline="#59748c", width=2
        )

        arena.create_text(
            50, 63, anchor="w",
            text=f"{active['name']}  Lv.{active['level']}",
            fill=TEXT,
            font=("Courier New", 13, "bold")
        )

        arena.create_text(
            50, 89, anchor="w",
            text=f"HP: {active['hp']} / {active['max_hp']}",
            fill=TEXT,
            font=("Courier New", 10)
        )

        self.hp_bar(
            arena, 50, 105, 295,
            active["hp"], active["max_hp"]
        )

        self.draw_battle_sprite(
            arena, active["name"], 170, 140
        )

        # Battle log
        log_frame = tk.Frame(
            self.root, bg=PANEL, padx=12, pady=5
        )
        log_frame.pack(fill="x", padx=25, pady=5)

        for line in self.log[-2:]:
            self.label(
                log_frame, line, 9, TEXT
            ).pack(anchor="w")

        actions = tk.Frame(self.root, bg=BG)
        actions.pack(pady=4)

        if self.battle_active:
            moves = CREATURES[active["name"]]["moves"]

            for i, move in enumerate(moves):
                name, power, move_type = move

                text = (
                    f"{name} ({power} power)"
                    if power else f"{name} (healing)"
                )

                colour = ELEMENTS.get(move_type, LIGHT)

                self.button(
                    actions, text,
                    lambda m=move: self.use_move(m),
                    colour, 23
                ).grid(
                    row=i // 2, column=i % 2,
                    padx=4, pady=3
                )

            self.button(
                actions, "USE POTION",
                self.use_potion, LIGHT, 23
            ).grid(row=2, column=0, padx=4, pady=3)

            self.button(
                actions, "CAPTURE",
                self.capture, "#66528a", 23
            ).grid(row=2, column=1, padx=4, pady=3)

            self.button(
                actions, "SWITCH ECHO",
                self.switch_in_battle, LIGHT, 23
            ).grid(row=3, column=0, padx=4, pady=3)

            self.button(
                actions, "DEFEND",
                self.defend, LIGHT, 23
            ).grid(row=3, column=1, padx=4, pady=3)

            self.button(
                actions, "FLEE",
                self.flee, "#793d47", 23
            ).grid(row=4, column=0, padx=4, pady=3)

        else:
            self.button(
                actions, "RETURN TO SANCTUARY",
                self.hub, GREEN, 30
            ).pack(pady=8)

    # ========================================================
    # COMBAT SYSTEM
    # ========================================================

    def damage(self, attacker, defender, move):
        name, power, move_type = move

        base = power + attacker["atk"] * 0.25
        amount = max(
            1, int(base - defender["def"] * 0.18)
        )

        defender_type = CREATURES[defender["name"]]["type"]
        multiplier = 1.0

        if ADVANTAGES.get(move_type) == defender_type:
            multiplier = 1.5

        critical = random.random() < 0.10

        if critical:
            multiplier *= 1.5

        amount = max(1, int(amount * multiplier))

        return amount, critical, multiplier

    def use_move(self, move):
        if not self.battle_active:
            return

        active = self.player["team"][0]
        name, power, move_type = move

        if power == 0:
            if active["hp"] >= active["max_hp"]:
                self.log.append("Your Echo is already at full HP!")
                self.battle_screen()
                return

            healing = max(1, int(active["max_hp"] * 0.25))

            active["hp"] = min(
                active["max_hp"],
                active["hp"] + healing
            )

            self.log.append(
                f"{name} restored {healing} HP!"
            )

        else:
            amount, critical, multiplier = self.damage(
                active, self.enemy, move
            )

            self.enemy["hp"] = max(
                0, self.enemy["hp"] - amount
            )

            self.log.append(
                f"{active['name']} used {name}! "
                f"{amount} damage."
            )

            if multiplier > 1:
                self.log.append("SUPER EFFECTIVE!")

            if critical:
                self.log.append("CRITICAL HIT!")

        if self.enemy["hp"] <= 0:
            self.win_battle()
            return

        self.enemy_turn()

    def enemy_turn(self):
        if not self.battle_active:
            return

        active = self.player["team"][0]

        moves = [
            move for move in CREATURES[self.enemy["name"]]["moves"]
            if move[1] > 0
        ]

        move = random.choice(moves)

        amount, critical, multiplier = self.damage(
            self.enemy, active, move
        )

        if self.defending:
            amount = max(1, int(amount * 0.5))
            self.defending = False

        active["hp"] = max(
            0, active["hp"] - amount
        )

        self.log.append(
            f"Wild {self.enemy['name']} used {move[0]}! "
            f"-{amount} HP."
        )

        if critical:
            self.log.append("The enemy landed a critical hit!")

        if active["hp"] <= 0:
            self.handle_knockout()
            return

        self.battle_screen()

    def defend(self):
        if not self.battle_active:
            return

        self.defending = True
        self.log.append("You brace yourself!")
        self.enemy_turn()

    # ========================================================
    # ITEMS
    # ========================================================

    def use_potion(self):
        if not self.battle_active:
            return

        active = self.player["team"][0]

        if self.items["Potion"] <= 0:
            self.log.append("You have no potions!")
            self.battle_screen()
            return

        if active["hp"] >= active["max_hp"]:
            self.log.append("Your Echo is already at full HP!")
            self.battle_screen()
            return

        self.items["Potion"] -= 1

        active["hp"] = min(
            active["max_hp"],
            active["hp"] + 40
        )

        self.log.append("Potion used! +40 HP.")
        self.enemy_turn()

    # ========================================================
    # SWITCHING CREATURES
    # ========================================================

    def switch_in_battle(self):
        if not self.battle_active:
            return

        available = [
            (i, creature)
            for i, creature in enumerate(self.player["team"])
            if i != 0 and creature["hp"] > 0
        ]

        if not available:
            self.log.append("No other healthy Echoes available!")
            self.battle_screen()
            return

        self.clear()
        self.header("Choose your Echo")

        for index, creature in available:
            frame = tk.Frame(
                self.root, bg=PANEL, padx=15, pady=8
            )
            frame.pack(fill="x", padx=55, pady=5)

            self.label(
                frame,
                f"{creature['name']} Lv.{creature['level']}  "
                f"HP {creature['hp']}/{creature['max_hp']}",
                11, TEXT, True
            ).pack(side="left")

            self.button(
                frame, "SELECT",
                lambda i=index: self.select_in_battle(i),
                LIGHT, 12
            ).pack(side="right")

        self.button(
            self.root, "CANCEL",
            self.battle_screen, PANEL, 25
        ).pack(pady=15)

    def select_in_battle(self, index):
        if not self.battle_active:
            return

        self.player["team"][0], self.player["team"][index] = (
            self.player["team"][index],
            self.player["team"][0]
        )

        self.log.append(
            f"You switched to {self.player['team'][0]['name']}!"
        )

        self.enemy_turn()

    def handle_knockout(self):
        active = self.player["team"][0]

        self.log.append(f"{active['name']} has fainted!")

        replacement = next(
            (
                i for i, creature in enumerate(self.player["team"])
                if i != 0 and creature["hp"] > 0
            ),
            None
        )

        if replacement is not None:
            self.player["team"][0], self.player["team"][replacement] = (
                self.player["team"][replacement],
                self.player["team"][0]
            )

            self.log.append(
                f"{self.player['team'][0]['name']} enters battle!"
            )

            self.battle_screen()

        else:
            self.battle_active = False
            self.log.append("Your entire team has fainted!")
            self.log.append("You retreat to the Sanctuary.")

            for creature in self.player["team"]:
                creature["hp"] = max(
                    1, creature["max_hp"] // 2
                )

            self.player["coins"] = max(
                0, self.player["coins"] - 20
            )

            self.save_game()
            self.battle_screen()

    # ========================================================
    # CAPTURE SYSTEM
    # ========================================================

    def capture(self):
        if not self.battle_active:
            return

        if len(self.player["team"]) >= 6:
            self.log.append("Your team is full!")
            self.battle_screen()
            return

        ratio = self.enemy["hp"] / self.enemy["max_hp"]
        chance = 0.15 + (1 - ratio) * 0.65

        if self.is_boss:
            chance *= 0.5

        if random.random() < chance:
            captured = make_creature(
                self.enemy["name"],
                self.enemy["level"]
            )

            captured["hp"] = max(1, self.enemy["hp"])

            self.player["team"].append(captured)
            self.player["captures"] += 1

            self.log.append(
                f"SUCCESS! {captured['name']} joined your team!"
            )

            self.battle_active = False
            self.save_game()
            self.battle_screen()

        else:
            self.log.append("The Echo broke free!")
            self.enemy_turn()

    def flee(self):
        if not self.battle_active:
            return

        if random.random() < 0.75:
            self.log.append("You successfully escaped!")
            self.battle_active = False
            self.battle_screen()
        else:
            self.log.append("You couldn't escape!")
            self.enemy_turn()

    # ========================================================
    # VICTORY AND LEVELS
    # ========================================================

    def win_battle(self):
        self.battle_active = False
        self.wins += 1

        active = self.player["team"][0]

        xp = 35 + self.enemy["level"] * 10
        coins = LOCATIONS[self.location]["reward"]

        active["xp"] += xp
        self.player["coins"] += coins

        self.log.append("VICTORY! Enemy defeated!")
        self.log.append(f"+{xp} XP | +{coins} coins")

        if self.is_boss:
            self.boss_cleared = self.wins
            self.player["coins"] += 150
            self.log.append("ANCIENT ECHO DEFEATED!")
            self.log.append("BONUS: 150 COINS!")
            self.is_boss = False

        while active["xp"] >= active["level"] * 100:
            active["xp"] -= active["level"] * 100
            active["level"] += 1

            active["max_hp"] = int(active["max_hp"] * 1.10)
            active["atk"] = int(active["atk"] * 1.10)
            active["def"] = int(active["def"] * 1.08)
            active["spd"] = int(active["spd"] * 1.05)

            active["hp"] = active["max_hp"]

            self.log.append(
                f"LEVEL UP! {active['name']} reached "
                f"level {active['level']}!"
            )

        active["hp"] = min(
            active["max_hp"],
            active["hp"] + 15
        )

        self.save_game()
        self.battle_screen()

    # ========================================================
    # TEAM COLLECTION
    # ========================================================

    def team_screen(self):
        self.clear()
        self.header("Your Echo collection")

        self.label(
            self.root,
            f"Collected: {len(self.player['team'])}/6",
            12, GOLD, True
        ).pack(pady=5)

        for index, creature in enumerate(self.player["team"]):
            frame = tk.Frame(
                self.root, bg=PANEL, padx=12, pady=5
            )
            frame.pack(fill="x", padx=45, pady=3)

            self.draw_sprite(
                frame, creature["name"], 2
            )

            info = tk.Frame(frame, bg=PANEL)
            info.pack(side="left", padx=15)

            self.label(
                info,
                f"{creature['name']}  Lv.{creature['level']}",
                12, GOLD, True
            ).pack(anchor="w")

            self.label(
                info,
                f"HP {creature['hp']}/{creature['max_hp']}  "
                f"ATK {creature['atk']}  DEF {creature['def']}",
                9, TEXT
            ).pack(anchor="w")

            self.label(
                info,
                f"XP {creature['xp']}/{creature['level'] * 100}",
                9, MUTED
            ).pack(anchor="w")

            if index == 0:
                self.label(
                    frame, "ACTIVE",
                    10, GREEN, True
                ).pack(side="right")
            else:
                self.button(
                    frame, "MAKE ACTIVE",
                    lambda i=index: self.select_team(i),
                    LIGHT, 14
                ).pack(side="right")

        self.button(
            self.root, "BACK TO SANCTUARY",
            self.hub, GREEN, 28
        ).pack(pady=10)

    def select_team(self, index):
        creature = self.player["team"][index]

        if creature["hp"] <= 0:
            messagebox.showwarning(
                "Unavailable",
                "This Echo has fainted. Restore it first."
            )
            return

        self.player["team"][0], self.player["team"][index] = (
            self.player["team"][index],
            self.player["team"][0]
        )

        self.save_game()
        self.hub()

    # ========================================================
    # SHOP
    # ========================================================

    def shop(self):
        self.clear()
        self.header("The Keeper's Market")

        self.label(
            self.root,
            f"Your balance: {self.player['coins']} coins",
            14, GOLD, True
        ).pack(pady=15)

        frame = tk.Frame(
            self.root, bg=PANEL, padx=25, pady=20
        )
        frame.pack(padx=70, fill="x")

        self.label(
            frame, "HEALING POTION",
            15, BLUE, True
        ).pack()

        self.label(
            frame,
            "Restores 40 HP during battle.\n"
            "Price: 40 coins.",
            10, MUTED
        ).pack(pady=10)

        self.button(
            frame, "BUY POTION - 40",
            self.buy_potion, GREEN, 28
        ).pack()

        self.button(
            self.root, "BACK",
            self.hub, PANEL, 28
        ).pack(pady=20)

    def buy_potion(self):
        if self.player["coins"] < 40:
            messagebox.showwarning(
                "Not enough coins",
                "You need 40 coins to buy a potion."
            )
            return

        self.player["coins"] -= 40
        self.items["Potion"] += 1

        self.save_game()
        self.shop()

    # ========================================================
    # CODEX
    # ========================================================

    def codex(self):
        self.clear()
        self.header("Echo Codex")

        self.label(
            self.root,
            "Discover the creatures inhabiting this world.",
            11, MUTED
        ).pack(pady=6)

        for name, data in CREATURES.items():
            owned = any(
                creature["name"] == name
                for creature in self.player["team"]
            )

            frame = tk.Frame(
                self.root, bg=PANEL, padx=12, pady=6
            )
            frame.pack(fill="x", padx=55, pady=3)

            if owned:
                status = "DISCOVERED"
                colour = ELEMENTS[data["type"]]
            else:
                status = "UNKNOWN"
                colour = MUTED

            self.label(
                frame,
                f"{status}  |  {name}  |  {data['type']}",
                10, colour, True
            ).pack(anchor="w")

        self.button(
            self.root, "BACK",
            self.hub, PANEL, 28
        ).pack(pady=12)


# ============================================================
# START THE GAME
# ============================================================

def main():
    root = tk.Tk()
    game = EchoBound(root)
    root.mainloop()


if __name__ == "__main__":
    main()
