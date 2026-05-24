"""
╔══════════════════════════════════════════════════════════════╗
║              SUMMER BODY — FITNESS TRACKER v1.0              ║
║         Тренировки · Питание · Геймификация · Тело           ║
╚══════════════════════════════════════════════════════════════╝
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog
import json
import os
import math
import random
from datetime import datetime, date, timedelta
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageDraw, ImageFont
import io

# ─────────────────────────────────────────────
#  НАСТРОЙКИ ТЕМЫ
# ─────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Цветовая палитра
C = {
    "bg":        "#0A0E1A",
    "bg2":       "#111827",
    "card":      "#161D2F",
    "card2":     "#1E2A3F",
    "accent":    "#FF6B35",
    "accent2":   "#FF9A5C",
    "gold":      "#FFD700",
    "green":     "#22C55E",
    "blue":      "#3B82F6",
    "purple":    "#8B5CF6",
    "red":       "#EF4444",
    "text":      "#F1F5F9",
    "text2":     "#94A3B8",
    "border":    "#2D3748",
}

DATA_FILE = "summer_body_data.json"

# ─────────────────────────────────────────────
#  ДАННЫЕ — УПРАЖНЕНИЯ И ПИТАНИЕ
# ─────────────────────────────────────────────
WORKOUTS = {
    "Похудение": {
        "Понедельник": [("Бег на месте", "3×60 сек"), ("Берпи", "3×10"), ("Прыжки со скакалкой", "3×45 сек"), ("Планка", "3×45 сек")],
        "Вторник":     [("Велосипед", "3×20"), ("Скручивания", "4×15"), ("Подъём ног", "3×12"), ("Боковая планка", "2×30 сек")],
        "Среда":       [("ОТДЫХ / лёгкая прогулка", "30 мин"), ],
        "Четверг":     [("Приседания", "4×15"), ("Выпады", "3×12"), ("Ягодичный мост", "3×20"), ("Прыжки на месте", "3×30 сек")],
        "Пятница":     [("Отжимания", "3×12"), ("Тяга гантелей", "3×12"), ("Разводка гантелей", "3×12"), ("Пресс", "4×20")],
        "Суббота":     [("Кардио HIIT", "20 мин"), ("Растяжка", "10 мин")],
        "Воскресенье": [("ОТДЫХ / йога", "20 мин")],
    },
    "Набор массы": {
        "Понедельник": [("Жим лёжа", "4×8"), ("Разводка гантелей", "3×10"), ("Отжимания широко", "3×12"), ("Французский жим", "3×10")],
        "Вторник":     [("Приседания со штангой", "4×8"), ("Жим ногами", "3×10"), ("Выпады с гантелями", "3×12"), ("Икры стоя", "4×15")],
        "Среда":       [("ОТДЫХ", "—")],
        "Четверг":     [("Тяга штанги", "4×8"), ("Подтягивания", "3×max"), ("Тяга гантели", "3×10"), ("Шраги", "3×15")],
        "Пятница":     [("Жим стоя", "4×8"), ("Тяга к подбородку", "3×10"), ("Подъём гантелей", "3×12"), ("Обратные отжимания", "3×12")],
        "Суббота":     [("Бицепс EZ-гриф", "4×10"), ("Молоток", "3×12"), ("Трицепс блок", "3×12"), ("Кистевые сгибания", "3×15")],
        "Воскресенье": [("ОТДЫХ / лёгкое кардио", "20 мин")],
    },
    "Рельеф": {
        "Понедельник": [("Суперсет: жим + разводка", "3×12"), ("Кроссовер", "3×15"), ("Отжимания", "3×15"), ("Трицепс верёвка", "3×15")],
        "Вторник":     [("Приседания паузой", "4×12"), ("Сплит-присед", "3×10"), ("Румынская тяга", "3×12"), ("Подъём на носки", "5×20")],
        "Среда":       [("HIIT кардио", "25 мин"), ("Пресс", "4×20")],
        "Четверг":     [("Подтягивания узким", "4×10"), ("Тяга горизонтального блока", "3×12"), ("Пуловер", "3×12"), ("Бицепс концентрат.", "3×12")],
        "Пятница":     [("Жим под углом", "4×12"), ("Кабельная разводка", "3×15"), ("Отж. на брусьях", "3×max"), ("Планка", "3×60 сек")],
        "Суббота":     [("Круговая тренировка", "3 круга"), ("Кардио", "20 мин")],
        "Воскресенье": [("ОТДЫХ", "—")],
    },
}

FOODS = {
    "Яйца варёные (2 шт)":         {"kcal": 155, "p": 13, "f": 11, "c": 1},
    "Куриная грудка (200г)":        {"kcal": 220, "p": 46, "f": 2,  "c": 0},
    "Овсянка (100г)":               {"kcal": 350, "p": 13, "f": 7,  "c": 60},
    "Творог 5% (200г)":             {"kcal": 180, "p": 26, "f": 10, "c": 6},
    "Гречка (200г готовой)":        {"kcal": 260, "p": 10, "f": 3,  "c": 50},
    "Рис бурый (200г готового)":    {"kcal": 218, "p": 5,  "f": 2,  "c": 46},
    "Лосось (150г)":                {"kcal": 250, "p": 33, "f": 14, "c": 0},
    "Банан (1 шт)":                 {"kcal": 105, "p": 1,  "f": 0,  "c": 27},
    "Протеиновый коктейль":         {"kcal": 130, "p": 25, "f": 2,  "c": 5},
    "Брокколи (200г)":              {"kcal": 68,  "p": 6,  "f": 1,  "c": 10},
    "Хлеб цельнозерновой (2 ломт)": {"kcal": 160, "p": 6,  "f": 2,  "c": 30},
    "Миндаль (30г)":                {"kcal": 174, "p": 6,  "f": 15, "c": 6},
    "Греческий йогурт (200г)":      {"kcal": 130, "p": 22, "f": 3,  "c": 6},
    "Арахисовая паста (2 ст.л.)":   {"kcal": 190, "p": 8,  "f": 16, "c": 6},
    "Говядина нежирная (150г)":     {"kcal": 213, "p": 32, "f": 9,  "c": 0},
    "Авокадо (½ шт)":               {"kcal": 120, "p": 1,  "f": 11, "c": 6},
    "Сладкий перец (1 шт)":         {"kcal": 31,  "p": 1,  "f": 0,  "c": 7},
    "Молоко 2.5% (200мл)":          {"kcal": 104, "p": 7,  "f": 5,  "c": 10},
}

ACHIEVEMENTS = [
    {"id": "first_workout",  "name": "Первый шаг",      "desc": "Выполни первую тренировку",   "icon": "🏃", "xp": 50},
    {"id": "week_streak",    "name": "Неделя без пауз",  "desc": "7 дней подряд тренировок",   "icon": "🔥", "xp": 200},
    {"id": "calorie_master", "name": "Диетолог",         "desc": "Попади в норму 5 дней подряд","icon": "🥗", "xp": 150},
    {"id": "level5",         "name": "Новичок+",         "desc": "Достигни 5-го уровня",        "icon": "⭐", "xp": 100},
    {"id": "level10",        "name": "Спортсмен",        "desc": "Достигни 10-го уровня",       "icon": "💪", "xp": 300},
    {"id": "weight_log",     "name": "Аналитик тела",    "desc": "Запиши вес 10 раз",           "icon": "📊", "xp": 100},
    {"id": "coins100",       "name": "Богатей",          "desc": "Накопи 100 монет",            "icon": "💰", "xp": 75},
    {"id": "workouts10",     "name": "Десятка",          "desc": "Сделай 10 тренировок",        "icon": "🏆", "xp": 250},
]

# ─────────────────────────────────────────────
#  ТЕМЫ ДЛЯ МАГАЗИНА
# ─────────────────────────────────────────────
THEMES = {
    "default": {
        "name": "🔥 Закат (по умолчанию)",
        "price": 0,
        "desc": "Оранжево-тёмная тема",
        "colors": {
            "bg": "#0A0E1A", "bg2": "#111827", "card": "#161D2F", "card2": "#1E2A3F",
            "accent": "#FF6B35", "accent2": "#FF9A5C",
            "gold": "#FFD700", "green": "#22C55E", "blue": "#3B82F6",
            "purple": "#8B5CF6", "red": "#EF4444",
            "text": "#F1F5F9", "text2": "#94A3B8", "border": "#2D3748",
        }
    },
    "ocean": {
        "name": "🌊 Океан",
        "price": 80,
        "desc": "Холодная синяя тема",
        "colors": {
            "bg": "#020B18", "bg2": "#0A1929", "card": "#0D2137", "card2": "#102845",
            "accent": "#00B4D8", "accent2": "#48CAE4",
            "gold": "#FFD700", "green": "#22C55E", "blue": "#0077B6",
            "purple": "#7B2FBE", "red": "#EF4444",
            "text": "#E0F7FA", "text2": "#80DEEA", "border": "#1A3A52",
        }
    },
    "forest": {
        "name": "🌿 Лес",
        "price": 80,
        "desc": "Зелёная природная тема",
        "colors": {
            "bg": "#0A1408", "bg2": "#111C0E", "card": "#162410", "card2": "#1C2E14",
            "accent": "#4ADE80", "accent2": "#86EFAC",
            "gold": "#FDE047", "green": "#16A34A", "blue": "#3B82F6",
            "purple": "#A855F7", "red": "#EF4444",
            "text": "#F0FDF4", "text2": "#86EFAC", "border": "#2D4A1E",
        }
    },
    "galaxy": {
        "name": "🌌 Галактика",
        "price": 150,
        "desc": "Фиолетово-космическая тема",
        "colors": {
            "bg": "#07040F", "bg2": "#0E0A1A", "card": "#150F26", "card2": "#1C1535",
            "accent": "#A855F7", "accent2": "#C084FC",
            "gold": "#FFD700", "green": "#22C55E", "blue": "#6366F1",
            "purple": "#7C3AED", "red": "#EF4444",
            "text": "#FAF5FF", "text2": "#C4B5FD", "border": "#2E1D5E",
        }
    },
    "gold": {
        "name": "👑 Золото",
        "price": 200,
        "desc": "Премиум золотая тема",
        "colors": {
            "bg": "#0F0A00", "bg2": "#1A1200", "card": "#241A00", "card2": "#2E2100",
            "accent": "#F59E0B", "accent2": "#FCD34D",
            "gold": "#FBBF24", "green": "#22C55E", "blue": "#3B82F6",
            "purple": "#8B5CF6", "red": "#EF4444",
            "text": "#FFFBEB", "text2": "#FDE68A", "border": "#44320A",
        }
    },
    "neon": {
        "name": "⚡ Неон",
        "price": 250,
        "desc": "Яркая киберпанк тема",
        "colors": {
            "bg": "#000000", "bg2": "#050505", "card": "#0A0A0A", "card2": "#111111",
            "accent": "#FF0080", "accent2": "#FF40A0",
            "gold": "#FFFF00", "green": "#00FF41", "blue": "#00BFFF",
            "purple": "#BF00FF", "red": "#FF0000",
            "text": "#FFFFFF", "text2": "#AAAAAA", "border": "#333333",
        }
    },
}

def apply_theme(theme_id):
    """Применить тему — обновить глобальный словарь C"""
    theme = THEMES.get(theme_id, THEMES["default"])
    C.update(theme["colors"])


# ─────────────────────────────────────────────
#  МЕНЕДЖЕР ДАННЫХ
# ─────────────────────────────────────────────
class DataManager:
    def __init__(self):
        self.data = self.load()

    def load(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                # Миграция старых сохранений
                if "owned_themes" not in data:
                    data["owned_themes"] = ["default"]
                if "active_theme" not in data:
                    data["active_theme"] = "default"
                return data
            except:
                pass
        return self.default_data()

    def save(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def default_data(self):
        return {
            "profile": {
                "name": "Атлет",
                "goal": "Похудение",
                "age": 20,
                "weight_kg": 75,
                "height_cm": 175,
            },
            "character": {
                "level": 1,
                "xp": 0,
                "coins": 0,
                "total_workouts": 0,
                "streak": 0,
                "last_workout_date": "",
            },
            "achievements": [],
            "workout_log": [],
            "nutrition_log": [],
            "body_log": [],
            "owned_themes": ["default"],
            "active_theme": "default",
        }

    def get(self, *keys):
        d = self.data
        for k in keys:
            d = d[k]
        return d

    def set(self, keys, value):
        d = self.data
        for k in keys[:-1]:
            d = d[k]
        d[keys[-1]] = value
        self.save()

    def xp_for_level(self, lvl):
        return int(100 * (lvl ** 1.5))

    def add_xp(self, amount):
        char = self.data["character"]
        char["xp"] += amount
        char["coins"] += amount // 10
        needed = self.xp_for_level(char["level"])
        while char["xp"] >= needed:
            char["xp"] -= needed
            char["level"] += 1
            needed = self.xp_for_level(char["level"])
        self.save()

    def unlock_achievement(self, aid):
        if aid not in self.data["achievements"]:
            self.data["achievements"].append(aid)
            for a in ACHIEVEMENTS:
                if a["id"] == aid:
                    self.add_xp(a["xp"])
                    break
            self.save()
            return True
        return False

    def log_workout(self, exercises):
        today = str(date.today())
        entry = {
            "date": today,
            "exercises": exercises,
            "timestamp": datetime.now().strftime("%H:%M"),
        }
        self.data["workout_log"].append(entry)
        char = self.data["character"]
        char["total_workouts"] += 1

        # Стрик
        if char["last_workout_date"] == str(date.today() - timedelta(days=1)):
            char["streak"] += 1
        elif char["last_workout_date"] != today:
            char["streak"] = 1
        char["last_workout_date"] = today

        self.add_xp(50 + len(exercises) * 5)
        self.save()

        # Проверка достижений
        if char["total_workouts"] == 1:
            self.unlock_achievement("first_workout")
        if char["total_workouts"] >= 10:
            self.unlock_achievement("workouts10")
        if char["streak"] >= 7:
            self.unlock_achievement("week_streak")
        if char["level"] >= 5:
            self.unlock_achievement("level5")
        if char["level"] >= 10:
            self.unlock_achievement("level10")
        if char["coins"] >= 100:
            self.unlock_achievement("coins100")

    def log_nutrition(self, foods_list):
        today = str(date.today())
        entry = {
            "date": today,
            "foods": foods_list,
            "timestamp": datetime.now().strftime("%H:%M"),
        }
        self.data["nutrition_log"].append(entry)
        self.add_xp(10)
        self.save()

    def log_body(self, weight, measurements):
        entry = {
            "date": str(date.today()),
            "weight": weight,
            "measurements": measurements,
        }
        self.data["body_log"].append(entry)
        self.unlock_achievement("weight_log") if len(self.data["body_log"]) >= 10 else None
        self.save()

    def get_today_nutrition(self):
        today = str(date.today())
        totals = {"kcal": 0, "p": 0, "f": 0, "c": 0}
        for entry in self.data["nutrition_log"]:
            if entry["date"] == today:
                for fname in entry["foods"]:
                    if fname in FOODS:
                        for k in totals:
                            totals[k] += FOODS[fname][k]
        return totals

    def get_daily_norm(self):
        p = self.data["profile"]
        w = p.get("weight_kg", 75)
        h = p.get("height_cm", 175)
        a = p.get("age", 20)
        bmr = 10 * w + 6.25 * h - 5 * a + 5
        goal = p.get("goal", "Похудение")
        if goal == "Похудение":
            kcal = int(bmr * 1.375 * 0.85)
            return {"kcal": kcal, "p": int(w * 1.8), "f": int(w * 0.8), "c": int((kcal * 0.4) / 4)}
        elif goal == "Набор массы":
            kcal = int(bmr * 1.55 * 1.15)
            return {"kcal": kcal, "p": int(w * 2.2), "f": int(w * 1.0), "c": int((kcal * 0.5) / 4)}
        else:
            kcal = int(bmr * 1.55)
            return {"kcal": kcal, "p": int(w * 2.0), "f": int(w * 0.9), "c": int((kcal * 0.45) / 4)}


# ─────────────────────────────────────────────
#  ВСПОМОГАТЕЛЬНЫЕ ВИДЖЕТЫ
# ─────────────────────────────────────────────
class StatCard(ctk.CTkFrame):
    def __init__(self, master, title, value, unit="", color=C["accent"], **kw):
        super().__init__(master, fg_color=C["card"], corner_radius=12,
                         border_width=1, border_color=C["border"], **kw)
        ctk.CTkLabel(self, text=title, font=("Helvetica", 11), text_color=C["text2"]).pack(pady=(12,2))
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack()
        ctk.CTkLabel(row, text=str(value), font=("Helvetica", 28, "bold"), text_color=color).pack(side="left")
        ctk.CTkLabel(row, text=unit, font=("Helvetica", 12), text_color=C["text2"]).pack(side="left", padx=(4,0))
        ctk.CTkFrame(self, height=3, fg_color=color, corner_radius=2).pack(fill="x", padx=16, pady=(8,12))


class ProgressBar(ctk.CTkFrame):
    def __init__(self, master, label, value, max_val, color=C["accent"], **kw):
        super().__init__(master, fg_color="transparent", **kw)
        pct = min(value / max_val, 1.0) if max_val > 0 else 0
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(fill="x")
        ctk.CTkLabel(row, text=label, font=("Helvetica", 12), text_color=C["text"]).pack(side="left")
        ctk.CTkLabel(row, text=f"{value}/{max_val}", font=("Helvetica", 11), text_color=C["text2"]).pack(side="right")
        bar_bg = ctk.CTkFrame(self, height=8, fg_color=C["card2"], corner_radius=4)
        bar_bg.pack(fill="x", pady=(4,0))
        bar_bg.update_idletasks()
        w = bar_bg.winfo_reqwidth()
        fill_w = int(w * pct) if w > 0 else 0
        if fill_w > 0:
            ctk.CTkFrame(bar_bg, height=8, width=fill_w, fg_color=color, corner_radius=4).place(x=0, y=0)


class SectionHeader(ctk.CTkFrame):
    def __init__(self, master, title, emoji="", **kw):
        super().__init__(master, fg_color="transparent", **kw)
        ctk.CTkLabel(self, text=f"{emoji}  {title}",
                     font=("Helvetica", 18, "bold"), text_color=C["text"]).pack(side="left")
        ctk.CTkFrame(self, height=2, fg_color=C["accent"], corner_radius=1).pack(
            side="left", fill="x", expand=True, padx=(12, 0))


# ─────────────────────────────────────────────
#  ЭКРАНЫ
# ─────────────────────────────────────────────
class DashboardScreen(ctk.CTkScrollableFrame):
    def __init__(self, master, dm: DataManager, **kw):
        super().__init__(master, fg_color=C["bg"], **kw)
        self.dm = dm
        self.build()

    def build(self):
        for w in self.winfo_children():
            w.destroy()

        char = self.dm.data["character"]
        profile = self.dm.data["profile"]
        today_nut = self.dm.get_today_nutrition()
        norm = self.dm.get_daily_norm()

        # Заголовок
        hero = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=16,
                            border_width=1, border_color=C["border"])
        hero.pack(fill="x", padx=20, pady=(20, 12))

        ctk.CTkLabel(hero, text="☀️  SUMMER BODY",
                     font=("Helvetica", 26, "bold"), text_color=C["accent"]).pack(pady=(16, 4))
        ctk.CTkLabel(hero, text=f"Привет, {profile['name']}! Цель: {profile['goal']}",
                     font=("Helvetica", 14), text_color=C["text2"]).pack(pady=(0, 4))
        ctk.CTkLabel(hero, text=datetime.now().strftime("📅 %A, %d %B %Y"),
                     font=("Helvetica", 12), text_color=C["text2"]).pack(pady=(0, 16))

        # Персонаж
        char_frame = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=16,
                                  border_width=1, border_color=C["border"])
        char_frame.pack(fill="x", padx=20, pady=6)

        lvl = char["level"]
        xp = char["xp"]
        needed = self.dm.xp_for_level(lvl)

        ctk.CTkLabel(char_frame, text="⚡  ПЕРСОНАЖ",
                     font=("Helvetica", 13, "bold"), text_color=C["text2"]).pack(pady=(14, 6))

        body_emoji = "🥚" if lvl < 3 else "🐣" if lvl < 5 else "🐥" if lvl < 8 else "💪" if lvl < 12 else "🦾" if lvl < 18 else "🏆"
        ctk.CTkLabel(char_frame, text=body_emoji, font=("Helvetica", 48)).pack()

        ctk.CTkLabel(char_frame, text=f"Уровень {lvl}",
                     font=("Helvetica", 20, "bold"), text_color=C["gold"]).pack()

        xp_row = ctk.CTkFrame(char_frame, fg_color="transparent")
        xp_row.pack(fill="x", padx=24)
        ctk.CTkLabel(xp_row, text=f"XP: {xp}/{needed}",
                     font=("Helvetica", 11), text_color=C["text2"]).pack(side="left")
        ctk.CTkLabel(xp_row, text=f"🪙 {char['coins']}",
                     font=("Helvetica", 11), text_color=C["gold"]).pack(side="right")

        xp_bar = ctk.CTkProgressBar(char_frame, height=10, corner_radius=5,
                                    fg_color=C["card2"], progress_color=C["gold"])
        xp_bar.set(xp / needed if needed > 0 else 0)
        xp_bar.pack(fill="x", padx=24, pady=(4, 16))

        # Стат-карточки
        stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        stats_frame.pack(fill="x", padx=20, pady=6)
        stats_frame.columnconfigure((0, 1, 2), weight=1)

        StatCard(stats_frame, "🔥 Стрик", char["streak"], "дней",
                 C["accent"]).grid(row=0, column=0, padx=4, sticky="nsew")
        StatCard(stats_frame, "🏋️ Тренировок", char["total_workouts"], "",
                 C["blue"]).grid(row=0, column=1, padx=4, sticky="nsew")

        body_logs = self.dm.data["body_log"]
        last_w = body_logs[-1]["weight"] if body_logs else profile["weight_kg"]
        StatCard(stats_frame, "⚖️ Вес", last_w, "кг",
                 C["purple"]).grid(row=0, column=2, padx=4, sticky="nsew")

        # Калории сегодня
        nut_frame = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=16,
                                 border_width=1, border_color=C["border"])
        nut_frame.pack(fill="x", padx=20, pady=6)
        ctk.CTkLabel(nut_frame, text="🥗  ПИТАНИЕ СЕГОДНЯ",
                     font=("Helvetica", 13, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

        for label, val, mx, col in [
            ("Калории", today_nut["kcal"], norm["kcal"], C["accent"]),
            ("Белки (г)", today_nut["p"],    norm["p"],    C["blue"]),
            ("Жиры (г)",  today_nut["f"],    norm["f"],    C["gold"]),
            ("Углеводы (г)", today_nut["c"], norm["c"],    C["green"]),
        ]:
            f = ctk.CTkFrame(nut_frame, fg_color="transparent")
            f.pack(fill="x", padx=20, pady=2)
            row = ctk.CTkFrame(f, fg_color="transparent")
            row.pack(fill="x")
            ctk.CTkLabel(row, text=label, font=("Helvetica", 12), text_color=C["text"]).pack(side="left")
            ctk.CTkLabel(row, text=f"{val}/{mx}", font=("Helvetica", 11), text_color=C["text2"]).pack(side="right")
            pb = ctk.CTkProgressBar(f, height=8, corner_radius=4,
                                    fg_color=C["card2"], progress_color=col)
            pb.set(min(val / mx, 1.0) if mx > 0 else 0)
            pb.pack(fill="x", pady=(3, 4))

        ctk.CTkFrame(nut_frame, height=8, fg_color="transparent").pack()

        # Тренировка дня
        goal = profile.get("goal", "Похудение")
        weekday_names = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
        today_name = weekday_names[date.today().weekday()]
        plan = WORKOUTS.get(goal, {}).get(today_name, [])

        wod_frame = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=16,
                                 border_width=1, border_color=C["border"])
        wod_frame.pack(fill="x", padx=20, pady=6)
        ctk.CTkLabel(wod_frame, text=f"💪  ТРЕНИРОВКА — {today_name.upper()}",
                     font=("Helvetica", 13, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

        for i, (ex, sets) in enumerate(plan):
            row = ctk.CTkFrame(wod_frame, fg_color=C["card2"] if i % 2 == 0 else "transparent",
                               corner_radius=8)
            row.pack(fill="x", padx=16, pady=2)
            ctk.CTkLabel(row, text=f"  {i+1}. {ex}", font=("Helvetica", 13),
                         text_color=C["text"]).pack(side="left", pady=8)
            ctk.CTkLabel(row, text=f"{sets}  ", font=("Helvetica", 12),
                         text_color=C["accent2"]).pack(side="right")

        ctk.CTkFrame(wod_frame, height=12, fg_color="transparent").pack()

        # Достижения (последние)
        ach_frame = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=16,
                                 border_width=1, border_color=C["border"])
        ach_frame.pack(fill="x", padx=20, pady=(6, 20))
        ctk.CTkLabel(ach_frame, text="🏆  ДОСТИЖЕНИЯ",
                     font=("Helvetica", 13, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

        unlocked = self.dm.data["achievements"]
        grid = ctk.CTkFrame(ach_frame, fg_color="transparent")
        grid.pack(padx=16, pady=(0, 14))

        for i, ach in enumerate(ACHIEVEMENTS):
            col = i % 4
            row_n = i // 4
            done = ach["id"] in unlocked
            card = ctk.CTkFrame(grid, fg_color=C["card2"] if done else C["bg"],
                                corner_radius=10, width=80, height=80,
                                border_width=1 if done else 0,
                                border_color=C["gold"] if done else C["border"])
            card.grid(row=row_n, column=col, padx=4, pady=4)
            card.grid_propagate(False)
            ctk.CTkLabel(card, text=ach["icon"] if done else "🔒",
                         font=("Helvetica", 22)).place(relx=0.5, rely=0.35, anchor="center")
            ctk.CTkLabel(card, text=ach["name"] if done else "???",
                         font=("Helvetica", 9),
                         text_color=C["gold"] if done else C["text2"],
                         wraplength=72).place(relx=0.5, rely=0.78, anchor="center")


class WorkoutScreen(ctk.CTkScrollableFrame):
    def __init__(self, master, dm: DataManager, refresh_cb=None, **kw):
        super().__init__(master, fg_color=C["bg"], **kw)
        self.dm = dm
        self.refresh_cb = refresh_cb
        self.checks = {}
        self.build()

    def build(self):
        for w in self.winfo_children():
            w.destroy()
        self.checks = {}

        profile = self.dm.data["profile"]
        goal = profile.get("goal", "Похудение")
        weekday_names = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

        ctk.CTkLabel(self, text="🏋️  ПЛАН ТРЕНИРОВОК",
                     font=("Helvetica", 22, "bold"), text_color=C["text"]).pack(pady=(20, 4))
        ctk.CTkLabel(self, text=f"Цель: {goal}", font=("Helvetica", 14),
                     text_color=C["accent"]).pack(pady=(0, 16))

        today_idx = date.today().weekday()

        for idx, day in enumerate(weekday_names):
            plan = WORKOUTS.get(goal, {}).get(day, [])
            is_today = idx == today_idx

            card = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                                border_width=2 if is_today else 1,
                                border_color=C["accent"] if is_today else C["border"])
            card.pack(fill="x", padx=20, pady=6)

            header = ctk.CTkFrame(card, fg_color="transparent")
            header.pack(fill="x", padx=16, pady=(12, 6))

            day_color = C["accent"] if is_today else C["text"]
            ctk.CTkLabel(header, text=f"{'📍 ' if is_today else ''}{day}",
                         font=("Helvetica", 15, "bold"), text_color=day_color).pack(side="left")
            if is_today:
                ctk.CTkLabel(header, text="СЕГОДНЯ", font=("Helvetica", 10, "bold"),
                             text_color=C["bg"], fg_color=C["accent"],
                             corner_radius=6, width=60, height=20).pack(side="right")

            if idx not in self.checks:
                self.checks[idx] = []

            for ex, sets in plan:
                row = ctk.CTkFrame(card, fg_color="transparent")
                row.pack(fill="x", padx=16, pady=2)
                var = tk.BooleanVar()
                if is_today:
                    chk = ctk.CTkCheckBox(row, text=ex, variable=var,
                                          font=("Helvetica", 13), text_color=C["text"],
                                          fg_color=C["accent"], hover_color=C["accent2"])
                    chk.pack(side="left")
                    self.checks[idx].append((ex, var))
                else:
                    ctk.CTkLabel(row, text=f"  • {ex}", font=("Helvetica", 13),
                                 text_color=C["text2"]).pack(side="left")
                ctk.CTkLabel(row, text=sets, font=("Helvetica", 11),
                             text_color=C["accent2"]).pack(side="right")

            ctk.CTkFrame(card, height=8, fg_color="transparent").pack()

        # Кнопка завершить
        btn = ctk.CTkButton(self, text="✅  Завершить тренировку (+50 XP)",
                            font=("Helvetica", 15, "bold"),
                            fg_color=C["accent"], hover_color=C["accent2"],
                            height=50, corner_radius=12,
                            command=self.finish_workout)
        btn.pack(padx=20, pady=(8, 24))

    def finish_workout(self):
        today_idx = date.today().weekday()
        done = [(ex, True) for ex, var in self.checks.get(today_idx, []) if var.get()]
        if not done:
            messagebox.showwarning("Пусто", "Сначала отметь хотя бы одно упражнение!")
            return
        self.dm.log_workout([ex for ex, _ in done])
        messagebox.showinfo("🔥 Отлично!", f"Тренировка записана!\n+50 XP · Выполнено: {len(done)} упражнений\nСтрик: {self.dm.data['character']['streak']} дней")
        if self.refresh_cb:
            self.refresh_cb()
        self.build()


class NutritionScreen(ctk.CTkScrollableFrame):
    def __init__(self, master, dm: DataManager, refresh_cb=None, **kw):
        super().__init__(master, fg_color=C["bg"], **kw)
        self.dm = dm
        self.refresh_cb = refresh_cb
        self.food_vars = {}
        self.build()

    def build(self):
        for w in self.winfo_children():
            w.destroy()
        self.food_vars = {}

        norm = self.dm.get_daily_norm()
        today = self.dm.get_today_nutrition()

        ctk.CTkLabel(self, text="🥗  ДНЕВНИК ПИТАНИЯ",
                     font=("Helvetica", 22, "bold"), text_color=C["text"]).pack(pady=(20, 4))
        ctk.CTkLabel(self, text="Отметь что съел сегодня",
                     font=("Helvetica", 14), text_color=C["text2"]).pack(pady=(0, 12))

        # Прогресс БЖУ
        macro_card = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                                  border_width=1, border_color=C["border"])
        macro_card.pack(fill="x", padx=20, pady=8)
        ctk.CTkLabel(macro_card, text="📊 ПРОГРЕСС ЗА ДЕНЬ",
                     font=("Helvetica", 13, "bold"), text_color=C["text2"]).pack(pady=(14, 6))

        for label, val, mx, col in [
            (f"🔥 Калории", today["kcal"], norm["kcal"], C["accent"]),
            (f"💪 Белки",   today["p"],    norm["p"],    C["blue"]),
            (f"🫒 Жиры",    today["f"],    norm["f"],    C["gold"]),
            (f"🍚 Углеводы",today["c"],    norm["c"],    C["green"]),
        ]:
            f = ctk.CTkFrame(macro_card, fg_color="transparent")
            f.pack(fill="x", padx=20, pady=3)
            r = ctk.CTkFrame(f, fg_color="transparent")
            r.pack(fill="x")
            ctk.CTkLabel(r, text=label, font=("Helvetica", 12), text_color=C["text"]).pack(side="left")
            pct = int(min(val/mx*100, 100)) if mx > 0 else 0
            ctk.CTkLabel(r, text=f"{val} / {mx}  ({pct}%)",
                         font=("Helvetica", 11), text_color=C["text2"]).pack(side="right")
            pb = ctk.CTkProgressBar(f, height=10, corner_radius=5,
                                    fg_color=C["card2"], progress_color=col)
            pb.set(min(val/mx, 1.0) if mx > 0 else 0)
            pb.pack(fill="x", pady=(3, 4))
        ctk.CTkFrame(macro_card, height=8, fg_color="transparent").pack()

        # Список продуктов
        ctk.CTkLabel(self, text="Выбери продукты:",
                     font=("Helvetica", 15, "bold"), text_color=C["text"]).pack(anchor="w", padx=20, pady=(12, 6))

        for food, vals in FOODS.items():
            var = tk.BooleanVar()
            self.food_vars[food] = var
            row = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=10,
                               border_width=1, border_color=C["border"])
            row.pack(fill="x", padx=20, pady=3)
            chk = ctk.CTkCheckBox(row, text=food, variable=var,
                                  font=("Helvetica", 13), text_color=C["text"],
                                  fg_color=C["green"], hover_color="#16a34a",
                                  width=20)
            chk.pack(side="left", padx=12, pady=10)
            info = f"🔥{vals['kcal']} kcal  💪{vals['p']}г  🫒{vals['f']}г  🍚{vals['c']}г"
            ctk.CTkLabel(row, text=info, font=("Helvetica", 10),
                         text_color=C["text2"]).pack(side="right", padx=12)

        btn = ctk.CTkButton(self, text="✅  Сохранить приём пищи (+10 XP)",
                            font=("Helvetica", 15, "bold"),
                            fg_color=C["green"], hover_color="#16a34a",
                            height=50, corner_radius=12,
                            command=self.save_meal)
        btn.pack(padx=20, pady=(12, 24))

    def save_meal(self):
        selected = [f for f, var in self.food_vars.items() if var.get()]
        if not selected:
            messagebox.showwarning("Пусто", "Выбери хотя бы один продукт!")
            return
        self.dm.log_nutrition(selected)
        totals = {k: sum(FOODS[f][k] for f in selected) for k in ["kcal","p","f","c"]}
        messagebox.showinfo("✅ Записано!",
            f"Приём пищи сохранён!\n"
            f"🔥 {totals['kcal']} kcal  💪 {totals['p']}г белка\n"
            f"+10 XP")
        if self.refresh_cb:
            self.refresh_cb()
        self.build()


class BodyScreen(ctk.CTkScrollableFrame):
    def __init__(self, master, dm: DataManager, refresh_cb=None, **kw):
        super().__init__(master, fg_color=C["bg"], **kw)
        self.dm = dm
        self.refresh_cb = refresh_cb
        self.build()

    def build(self):
        for w in self.winfo_children():
            w.destroy()

        ctk.CTkLabel(self, text="📊  ОТСЛЕЖИВАНИЕ ТЕЛА",
                     font=("Helvetica", 22, "bold"), text_color=C["text"]).pack(pady=(20, 16))

        # Форма записи
        form = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                            border_width=1, border_color=C["border"])
        form.pack(fill="x", padx=20, pady=8)
        ctk.CTkLabel(form, text="➕  НОВАЯ ЗАПИСЬ",
                     font=("Helvetica", 14, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

        fields = {}
        field_defs = [
            ("weight",   "⚖️ Вес (кг)",        "75.0"),
            ("bicep",    "💪 Бицепс (см)",      "35"),
            ("waist",    "👗 Талия (см)",        "80"),
            ("chest",    "🫁 Грудь (см)",        "95"),
            ("hip",      "🍑 Бёдра (см)",        "90"),
        ]
        for key, label, ph in field_defs:
            row = ctk.CTkFrame(form, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=4)
            ctk.CTkLabel(row, text=label, font=("Helvetica", 13),
                         text_color=C["text"], width=160).pack(side="left")
            entry = ctk.CTkEntry(row, placeholder_text=ph, width=120,
                                 fg_color=C["card2"], border_color=C["border"],
                                 text_color=C["text"])
            entry.pack(side="right")
            fields[key] = entry

        def save_body():
            try:
                weight = float(fields["weight"].get() or 75)
                measurements = {k: float(fields[k].get() or 0) for k in ["bicep","waist","chest","hip"]}
                self.dm.log_body(weight, measurements)
                messagebox.showinfo("✅ Записано!", f"Вес {weight} кг сохранён!")
                if self.refresh_cb:
                    self.refresh_cb()
                self.build()
            except ValueError:
                messagebox.showerror("Ошибка", "Введи числа!")

        ctk.CTkButton(form, text="💾 Сохранить запись",
                      fg_color=C["purple"], hover_color="#7c3aed",
                      font=("Helvetica", 14, "bold"), height=44, corner_radius=10,
                      command=save_body).pack(padx=20, pady=(8, 16))

        # График веса
        logs = self.dm.data["body_log"]
        if len(logs) >= 2:
            chart_frame = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                                       border_width=1, border_color=C["border"])
            chart_frame.pack(fill="x", padx=20, pady=8)
            ctk.CTkLabel(chart_frame, text="📈  ДИНАМИКА ВЕСА",
                         font=("Helvetica", 14, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

            dates = [l["date"][-5:] for l in logs[-14:]]
            weights = [l["weight"] for l in logs[-14:]]

            fig, ax = plt.subplots(figsize=(6, 2.8), facecolor="#161D2F")
            ax.set_facecolor("#0A0E1A")
            ax.plot(dates, weights, color="#FF6B35", linewidth=2.5, marker="o",
                    markersize=6, markerfacecolor="#FFD700")
            ax.fill_between(range(len(weights)), weights,
                            alpha=0.15, color="#FF6B35")
            ax.set_xticks(range(len(dates)))
            ax.set_xticklabels(dates, color="#94A3B8", fontsize=8, rotation=30)
            ax.tick_params(colors="#94A3B8", labelsize=9)
            for spine in ax.spines.values():
                spine.set_color("#2D3748")
            ax.yaxis.tick_right()
            ax.set_ylabel("кг", color="#94A3B8", fontsize=9)
            ax.yaxis.set_label_position("right")
            plt.tight_layout(pad=0.5)

            canvas = FigureCanvasTkAgg(fig, master=chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(padx=16, pady=(0, 14), fill="x")
            plt.close(fig)

        # История записей
        if logs:
            hist_card = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                                     border_width=1, border_color=C["border"])
            hist_card.pack(fill="x", padx=20, pady=(8, 24))
            ctk.CTkLabel(hist_card, text="📋  ИСТОРИЯ",
                         font=("Helvetica", 14, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

            for entry in reversed(logs[-10:]):
                row = ctk.CTkFrame(hist_card, fg_color=C["card2"], corner_radius=8)
                row.pack(fill="x", padx=16, pady=3)
                ctk.CTkLabel(row, text=f"  📅 {entry['date']}",
                             font=("Helvetica", 12), text_color=C["text2"]).pack(side="left", pady=8)
                ctk.CTkLabel(row, text=f"⚖️ {entry['weight']} кг  ",
                             font=("Helvetica", 13, "bold"), text_color=C["accent"]).pack(side="right", pady=8)

            ctk.CTkFrame(hist_card, height=8, fg_color="transparent").pack()


class ProfileScreen(ctk.CTkScrollableFrame):
    def __init__(self, master, dm: DataManager, refresh_cb=None, **kw):
        super().__init__(master, fg_color=C["bg"], **kw)
        self.dm = dm
        self.refresh_cb = refresh_cb
        self.build()

    def build(self):
        for w in self.winfo_children():
            w.destroy()

        ctk.CTkLabel(self, text="👤  ПРОФИЛЬ",
                     font=("Helvetica", 22, "bold"), text_color=C["text"]).pack(pady=(20, 16))

        p = self.dm.data["profile"]
        form = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                            border_width=1, border_color=C["border"])
        form.pack(fill="x", padx=20, pady=8)
        ctk.CTkLabel(form, text="✏️  НАСТРОЙКИ ПРОФИЛЯ",
                     font=("Helvetica", 14, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

        fields = {}
        defs = [
            ("name",       "Имя",          p.get("name", "Атлет"),       "text"),
            ("age",        "Возраст",       str(p.get("age", 20)),         "num"),
            ("weight_kg",  "Вес (кг)",      str(p.get("weight_kg", 75)),   "num"),
            ("height_cm",  "Рост (см)",     str(p.get("height_cm", 175)),  "num"),
        ]
        for key, label, val, _ in defs:
            row = ctk.CTkFrame(form, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=5)
            ctk.CTkLabel(row, text=label, font=("Helvetica", 13),
                         text_color=C["text"], width=120).pack(side="left")
            e = ctk.CTkEntry(row, fg_color=C["card2"], border_color=C["border"],
                             text_color=C["text"], width=180)
            e.insert(0, val)
            e.pack(side="right")
            fields[key] = e

        # Цель
        goal_row = ctk.CTkFrame(form, fg_color="transparent")
        goal_row.pack(fill="x", padx=20, pady=5)
        ctk.CTkLabel(goal_row, text="Цель", font=("Helvetica", 13),
                     text_color=C["text"], width=120).pack(side="left")
        goal_var = ctk.StringVar(value=p.get("goal", "Похудение"))
        goal_menu = ctk.CTkOptionMenu(goal_row, variable=goal_var,
                                      values=["Похудение", "Набор массы", "Рельеф"],
                                      fg_color=C["card2"], button_color=C["accent"],
                                      text_color=C["text"], width=180)
        goal_menu.pack(side="right")

        def save_profile():
            try:
                self.dm.data["profile"]["name"] = fields["name"].get() or "Атлет"
                self.dm.data["profile"]["age"] = int(fields["age"].get() or 20)
                self.dm.data["profile"]["weight_kg"] = float(fields["weight_kg"].get() or 75)
                self.dm.data["profile"]["height_cm"] = int(fields["height_cm"].get() or 175)
                self.dm.data["profile"]["goal"] = goal_var.get()
                self.dm.save()
                messagebox.showinfo("✅ Сохранено!", "Профиль обновлён!")
                if self.refresh_cb:
                    self.refresh_cb()
                self.build()
            except ValueError:
                messagebox.showerror("Ошибка", "Проверь числовые поля!")

        ctk.CTkButton(form, text="💾 Сохранить профиль",
                      fg_color=C["blue"], hover_color="#2563eb",
                      font=("Helvetica", 14, "bold"), height=44, corner_radius=10,
                      command=save_profile).pack(padx=20, pady=(12, 16))

        # Инфо о персонаже
        char = self.dm.data["character"]
        char_card = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                                 border_width=1, border_color=C["border"])
        char_card.pack(fill="x", padx=20, pady=8)
        ctk.CTkLabel(char_card, text="⚡  СТАТИСТИКА ПЕРСОНАЖА",
                     font=("Helvetica", 14, "bold"), text_color=C["text2"]).pack(pady=(14, 8))

        stats = [
            ("⚔️ Уровень",      str(char["level"]),          C["gold"]),
            ("✨ Опыт",          f"{char['xp']} XP",          C["accent"]),
            ("🪙 Монеты",        str(char["coins"]),          C["gold"]),
            ("🏋️ Тренировок",   str(char["total_workouts"]), C["blue"]),
            ("🔥 Стрик",         f"{char['streak']} дн.",     C["accent"]),
        ]
        for label, val, col in stats:
            r = ctk.CTkFrame(char_card, fg_color="transparent")
            r.pack(fill="x", padx=20, pady=4)
            ctk.CTkLabel(r, text=label, font=("Helvetica", 13),
                         text_color=C["text"]).pack(side="left")
            ctk.CTkLabel(r, text=val, font=("Helvetica", 14, "bold"),
                         text_color=col).pack(side="right")

        ctk.CTkFrame(char_card, height=12, fg_color="transparent").pack()

        # Сброс данных
        reset_card = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                                  border_width=1, border_color=C["red"])
        reset_card.pack(fill="x", padx=20, pady=(8, 24))
        ctk.CTkLabel(reset_card, text="⚠️  ОПАСНАЯ ЗОНА",
                     font=("Helvetica", 13, "bold"), text_color=C["red"]).pack(pady=(12, 4))
        ctk.CTkLabel(reset_card, text="Сбросить все данные и начать заново",
                     font=("Helvetica", 12), text_color=C["text2"]).pack()

        def reset_all():
            if messagebox.askyesno("Сброс", "Удалить ВСЕ данные? Это нельзя отменить!"):
                self.dm.data = self.dm.default_data()
                self.dm.save()
                if self.refresh_cb:
                    self.refresh_cb()
                self.build()
                messagebox.showinfo("Готово", "Данные сброшены!")

        ctk.CTkButton(reset_card, text="🗑️ Сбросить данные",
                      fg_color="transparent", border_width=1, border_color=C["red"],
                      text_color=C["red"], hover_color="#7f1d1d",
                      height=40, corner_radius=10, command=reset_all).pack(pady=(8, 14))


# ─────────────────────────────────────────────
#  МАГАЗИН ТЕМ
# ─────────────────────────────────────────────
class ShopScreen(ctk.CTkScrollableFrame):
    def __init__(self, master, dm: DataManager, refresh_cb=None, **kw):
        super().__init__(master, fg_color=C["bg"], **kw)
        self.dm = dm
        self.refresh_cb = refresh_cb
        self.build()

    def build(self):
        for w in self.winfo_children():
            w.destroy()

        coins = self.dm.data["character"]["coins"]
        owned = self.dm.data.get("owned_themes", ["default"])
        active = self.dm.data.get("active_theme", "default")

        ctk.CTkLabel(self, text="🛍️  МАГАЗИН ТЕМ",
                     font=("Helvetica", 22, "bold"), text_color=C["text"]).pack(pady=(20, 4))
        ctk.CTkLabel(self, text="Трать монеты на новые цвета интерфейса",
                     font=("Helvetica", 14), text_color=C["text2"]).pack()

        # Баланс
        bal = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=12,
                           border_width=1, border_color=C["border"])
        bal.pack(fill="x", padx=20, pady=12)
        ctk.CTkLabel(bal, text=f"🪙 Ваш баланс: {coins} монет",
                     font=("Helvetica", 16, "bold"), text_color=C["gold"]).pack(pady=14)

        # Карточки тем
        for tid, theme in THEMES.items():
            is_owned = tid in owned
            is_active = tid == active
            can_afford = coins >= theme["price"]

            card = ctk.CTkFrame(self, fg_color=C["card"], corner_radius=14,
                                border_width=2,
                                border_color=C["accent"] if is_active else C["border"])
            card.pack(fill="x", padx=20, pady=6)

            # Превью цветов
            preview_row = ctk.CTkFrame(card, fg_color="transparent")
            preview_row.pack(fill="x", padx=16, pady=(14, 6))

            # Цветные кружки-превью
            dots_frame = ctk.CTkFrame(preview_row, fg_color="transparent")
            dots_frame.pack(side="left")
            preview_colors = [
                theme["colors"]["bg"],
                theme["colors"]["card"],
                theme["colors"]["accent"],
                theme["colors"]["accent2"],
                theme["colors"]["text2"],
            ]
            for pc in preview_colors:
                dot = ctk.CTkFrame(dots_frame, width=24, height=24,
                                   fg_color=pc, corner_radius=12)
                dot.pack(side="left", padx=2)
                dot.pack_propagate(False)

            # Бейдж активной темы
            if is_active:
                ctk.CTkLabel(preview_row, text="✅ АКТИВНА",
                             font=("Helvetica", 11, "bold"),
                             fg_color=C["accent"], text_color=C["bg"],
                             corner_radius=6, width=80, height=22).pack(side="right")

            # Инфо
            info_row = ctk.CTkFrame(card, fg_color="transparent")
            info_row.pack(fill="x", padx=16, pady=4)
            ctk.CTkLabel(info_row, text=theme["name"],
                         font=("Helvetica", 15, "bold"), text_color=C["text"]).pack(side="left")
            price_color = C["gold"] if tid == "default" else (C["green"] if can_afford else C["red"])
            price_text = "БЕСПЛАТНО" if theme["price"] == 0 else f"🪙 {theme['price']}"
            ctk.CTkLabel(info_row, text=price_text,
                         font=("Helvetica", 14, "bold"), text_color=price_color).pack(side="right")

            ctk.CTkLabel(card, text=theme["desc"],
                         font=("Helvetica", 12), text_color=C["text2"]).pack(anchor="w", padx=16)

            # Кнопка
            btn_frame = ctk.CTkFrame(card, fg_color="transparent")
            btn_frame.pack(fill="x", padx=16, pady=(8, 14))

            if is_active:
                ctk.CTkButton(btn_frame, text="Активна",
                              state="disabled", height=38, corner_radius=10,
                              fg_color=C["card2"], text_color=C["text2"]).pack(side="right")
            elif is_owned:
                ctk.CTkButton(btn_frame, text="🎨 Применить",
                              height=38, corner_radius=10,
                              fg_color=C["blue"], hover_color="#2563eb",
                              font=("Helvetica", 13, "bold"),
                              command=lambda t=tid: self.apply_theme(t)).pack(side="right")
            else:
                state = "normal" if can_afford else "disabled"
                fg = C["accent"] if can_afford else C["card2"]
                text = f"🛒 Купить за 🪙{theme['price']}" if can_afford else f"🔒 Нужно 🪙{theme['price']}"
                ctk.CTkButton(btn_frame, text=text,
                              height=38, corner_radius=10, state=state,
                              fg_color=fg, hover_color=C["accent2"],
                              font=("Helvetica", 13, "bold"),
                              command=lambda t=tid, p=theme["price"]: self.buy_theme(t, p)).pack(side="right")

        ctk.CTkFrame(self, height=20, fg_color="transparent").pack()

    def buy_theme(self, tid, price):
        coins = self.dm.data["character"]["coins"]
        if coins < price:
            messagebox.showwarning("Мало монет", f"Нужно {price} монет, у тебя {coins}!")
            return
        if messagebox.askyesno("Покупка", f"Купить тему «{THEMES[tid]['name']}» за {price} монет?"):
            self.dm.data["character"]["coins"] -= price
            self.dm.data.setdefault("owned_themes", ["default"]).append(tid)
            # Сразу применяем
            self.dm.data["active_theme"] = tid
            apply_theme(tid)
            self.dm.save()
            messagebox.showinfo("✅ Куплено!", f"Тема «{THEMES[tid]['name']}» активирована!\nИнтерфейс обновится после перезапуска вкладки.")
            if self.refresh_cb:
                self.refresh_cb()
            self.build()

    def apply_theme(self, tid):
        self.dm.data["active_theme"] = tid
        apply_theme(tid)
        self.dm.save()
        messagebox.showinfo("🎨 Тема применена!", f"«{THEMES[tid]['name']}» активирована!\nПерейди на другую вкладку чтобы увидеть изменения.")
        if self.refresh_cb:
            self.refresh_cb()
        self.build()


# ─────────────────────────────────────────────
#  ГЛАВНОЕ ПРИЛОЖЕНИЕ
# ─────────────────────────────────────────────
class SummerBodyApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("☀️  Summer Body — Fitness Tracker")
        self.geometry("900x700")
        self.minsize(820, 600)
        self.configure(fg_color=C["bg"])

        self.dm = DataManager()
        self.current_tab = "dashboard"
        self.screens = {}

        # Применить сохранённую тему при запуске
        saved_theme = self.dm.data.get("active_theme", "default")
        apply_theme(saved_theme)

        self.build_layout()
        self.show_tab("dashboard")

    def build_layout(self):
        # Левый сайдбар
        self.sidebar = ctk.CTkFrame(self, fg_color=C["card"], width=220,
                                    corner_radius=0, border_width=1,
                                    border_color=C["border"])
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Лого
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color=C["bg2"], corner_radius=12)
        logo_frame.pack(fill="x", padx=12, pady=16)
        ctk.CTkLabel(logo_frame, text="☀️", font=("Helvetica", 32)).pack(pady=(12, 4))
        ctk.CTkLabel(logo_frame, text="SUMMER", font=("Helvetica", 16, "bold"),
                     text_color=C["accent"]).pack()
        ctk.CTkLabel(logo_frame, text="BODY", font=("Helvetica", 11),
                     text_color=C["text2"]).pack(pady=(0, 12))

        # Кнопки навигации
        nav_items = [
            ("dashboard",  "🏠", "Главная"),
            ("workout",    "🏋️", "Тренировки"),
            ("nutrition",  "🥗", "Питание"),
            ("body",       "📊", "Тело"),
            ("shop",       "🛍️", "Магазин тем"),
            ("profile",    "👤", "Профиль"),
        ]
        self.nav_btns = {}
        for tab, icon, label in nav_items:
            btn = ctk.CTkButton(
                self.sidebar,
                text=f"  {icon}  {label}",
                font=("Helvetica", 14),
                anchor="w",
                height=46,
                corner_radius=10,
                fg_color="transparent",
                text_color=C["text2"],
                hover_color=C["card2"],
                command=lambda t=tab: self.show_tab(t),
            )
            btn.pack(fill="x", padx=12, pady=3)
            self.nav_btns[tab] = btn

        # Мини-стат внизу
        ctk.CTkFrame(self.sidebar, height=1, fg_color=C["border"]).pack(fill="x", padx=12, pady=8)
        self.lvl_label = ctk.CTkLabel(self.sidebar, text="",
                                      font=("Helvetica", 12), text_color=C["gold"])
        self.lvl_label.pack(pady=4)
        self.coins_label = ctk.CTkLabel(self.sidebar, text="",
                                        font=("Helvetica", 11), text_color=C["text2"])
        self.coins_label.pack(pady=(0, 12))
        self.update_sidebar_stats()

        # Основная область
        self.content = ctk.CTkFrame(self, fg_color=C["bg"], corner_radius=0)
        self.content.pack(side="left", fill="both", expand=True)

    def update_sidebar_stats(self):
        char = self.dm.data["character"]
        self.lvl_label.configure(text=f"⚡ Уровень {char['level']}")
        self.coins_label.configure(text=f"🪙 {char['coins']} монет")

    def show_tab(self, tab):
        # Сброс подсветки
        for t, btn in self.nav_btns.items():
            btn.configure(fg_color=C["accent"] if t == tab else "transparent",
                          text_color=C["text"] if t == tab else C["text2"])

        # Очистить контент
        for w in self.content.winfo_children():
            w.destroy()
        self.screens = {}

        # Показать нужный экран
        if tab == "dashboard":
            screen = DashboardScreen(self.content, self.dm)
        elif tab == "workout":
            screen = WorkoutScreen(self.content, self.dm, refresh_cb=self.refresh)
        elif tab == "nutrition":
            screen = NutritionScreen(self.content, self.dm, refresh_cb=self.refresh)
        elif tab == "body":
            screen = BodyScreen(self.content, self.dm, refresh_cb=self.refresh)
        elif tab == "shop":
            screen = ShopScreen(self.content, self.dm, refresh_cb=self.refresh)
        elif tab == "profile":
            screen = ProfileScreen(self.content, self.dm, refresh_cb=self.refresh)

        screen.pack(fill="both", expand=True)
        self.current_tab = tab

    def refresh(self):
        self.update_sidebar_stats()
        self.show_tab(self.current_tab)


# ─────────────────────────────────────────────
#  ЗАПУСК
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app = SummerBodyApp()
    app.mainloop()