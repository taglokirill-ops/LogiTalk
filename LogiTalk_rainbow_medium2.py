import customtkinter as ctk
import threading
import colorsys
from datetime import datetime

# ВАЖЛИВО:
# Цей файл використовує ChatClient з твого наявного client.py.
# server.py та client.py змінювати не потрібно.
from client import ChatClient

HOST = "7.tcp.eu.ngrok.io"
PORT = 27194

ctk.set_appearance_mode("dark")

LANGUAGES = {
    "Українська": {
        "subtitle": "Твій затишний куточок для спілкування",
        "login": "ВХІД ДО LOGITALK",
        "hint": "Вигадай нікнейм та приєднуйся до друзів",
        "nickname": "Твій нікнейм",
        "join": "УВІЙТИ В ЧАТ  →",
        "room": "Загальний чат",
        "online": "Підключено",
        "offline": "Немає з'єднання",
        "connecting": "Підключення…",
        "message": "Напиши повідомлення…",
        "send": "Надіслати",
        "language": "Мова",
        "theme": "Оформлення",
        "font": "Шрифт",
        "clear": "Очистити чат",
        "reconnect": "Перепідключити",
        "empty_name": "Спочатку введи нікнейм.",
        "not_connected": "Немає з'єднання. Перевір, чи запущений server.py.",
        "welcome": "Ласкаво просимо до новорічного LogiTalk!",
        "server_error": "Помилка підключення",
        "system": "СИСТЕМА",
    },
    "English": {
        "subtitle": "Your cozy little place to talk",
        "login": "WELCOME TO LOGITALK",
        "hint": "Choose a nickname and join your friends",
        "nickname": "Your nickname",
        "join": "JOIN CHAT  →",
        "room": "General chat",
        "online": "Connected",
        "offline": "Disconnected",
        "connecting": "Connecting…",
        "message": "Write a message…",
        "send": "Send",
        "language": "Language",
        "theme": "Theme",
        "font": "Font",
        "clear": "Clear chat",
        "reconnect": "Reconnect",
        "empty_name": "Please enter a nickname first.",
        "not_connected": "Not connected. Make sure server.py is running.",
        "welcome": "Welcome to LogiTalk Christmas!",
        "server_error": "Connection error",
        "system": "SYSTEM",
    },
}


class ChristmasLogiTalk(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.language = "Українська"
        self.accent = "#A78BFA"
        self.theme_choice = "Фіолетовий"
        self.username = ""
        self.font_size = 14
        self.rainbow_hue = 0.0
        self.rainbow_job = None
        self.open_step = 0
        self.final_width = 1000
        self.final_height = 700

        self.title("LogiTalk Christmas")
        self.geometry("430x310")
        self.configure(fg_color="#090D18")
        self.grid_columnconfigure(0, weight=1)
        # Центральна область займає весь вільний простір між шапкою та налаштуваннями.
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)
        self.minsize(760, 560)
        self.protocol("WM_DELETE_WINDOW", self.close_app)

        # Оригінальний client.py використовує ChatClient(on_event).
        # HOST і PORT (127.0.0.1:8080) уже налаштовані всередині client.py.
        self.chat_client = ChatClient(self._network_event)

        self.build_header()
        self.build_login()
        self.build_chat()
        self.build_settings()
        self.refresh_language()
        self.after(100, self.animate_open)

    def tr(self, key):
        return LANGUAGES[self.language][key]

    def build_header(self):
        self.header = ctk.CTkFrame(
            self, fg_color="#121A2B", corner_radius=0, height=88
        )
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_columnconfigure(0, weight=1)
        self.header.grid_propagate(False)

        self.festive_banner = ctk.CTkLabel(
            self.header,
            text="✦  MERRY CHRISTMAS  ✦  ❄  ✦  HAPPY NEW YEAR  ✦",
            text_color="#D9C7FF",
            font=ctk.CTkFont("Arial", 10, "bold")
        )
        self.festive_banner.grid(row=0, column=1, sticky="e", padx=18, pady=(8, 0))

        self.logo = ctk.CTkLabel(
            self.header,
            text="❄  LOGITALK  🎄",
            font=ctk.CTkFont("Arial", 25, "bold"),
            text_color=self.accent,
        )
        self.logo.grid(row=0, column=0, sticky="w", padx=24, pady=(12, 0))

        self.subtitle = ctk.CTkLabel(
            self.header, text="", text_color="#A8B4CC",
            font=ctk.CTkFont(size=12)
        )
        self.subtitle.grid(row=1, column=0, sticky="w", padx=28, pady=(0, 10))

        self.status = ctk.CTkLabel(
            self.header, text="●", text_color="#F59E0B",
            font=ctk.CTkFont(size=13, weight="bold")
        )
        self.status.grid(row=1, column=1, padx=18, pady=(0, 8))

    def build_login(self):
        self.login_frame = ctk.CTkFrame(
            self, fg_color="#151F33", corner_radius=22,
            border_width=2, border_color=self.accent
        )
        self.login_frame.grid(row=1, column=0, padx=20, pady=24)

        ctk.CTkLabel(
            self.login_frame, text="🎁   ❄   🎄",
            font=ctk.CTkFont(size=34)
        ).pack(pady=(25, 8))

        self.login_title = ctk.CTkLabel(
            self.login_frame, text="", text_color="#F4F0FF",
            font=ctk.CTkFont(size=23, weight="bold")
        )
        self.login_title.pack(padx=28, pady=5)

        self.login_hint = ctk.CTkLabel(
            self.login_frame, text="", text_color="#A8B4CC"
        )
        self.login_hint.pack(padx=24, pady=(0, 18))

        self.name_entry = ctk.CTkEntry(
            self.login_frame, width=330, height=44,
            fg_color="#0B1220", border_color="#34415E",
            placeholder_text=""
        )
        self.name_entry.pack(padx=30, pady=(0, 14))
        self.name_entry.bind("<Return>", lambda _event: self.login())

        self.join_button = ctk.CTkButton(
            self.login_frame, text="", width=330, height=44,
            fg_color=self.accent, text_color="#101020",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.login
        )
        self.join_button.pack(padx=30, pady=(0, 14))

        self.login_decoration = ctk.CTkLabel(
            self.login_frame,
            text="❄  ✧  🎄  ✧  🎁  ✧  ☃  ✧  ❄",
            text_color="#91A8D8",
            font=ctk.CTkFont(size=18)
        )
        self.login_decoration.pack(pady=(0, 18))

    def build_chat(self):
        self.chat_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.chat_frame.grid_columnconfigure(0, weight=1)
        self.chat_frame.grid_rowconfigure(1, weight=1)

        self.room_label = ctk.CTkLabel(
            self.chat_frame, text="", text_color="#D9D2FF",
            font=ctk.CTkFont(size=17, weight="bold")
        )
        self.room_label.grid(row=0, column=0, sticky="w", padx=5, pady=(0, 10))

        self.chat_box = ctk.CTkTextbox(
            self.chat_frame, fg_color="#121A2B", corner_radius=16,
            border_width=1, border_color="#27334D",
            font=ctk.CTkFont("Arial", self.font_size),
            wrap="word", state="disabled"
        )
        self.chat_box.grid(row=1, column=0, sticky="nsew")
        self.chat_box.tag_config("system", foreground="#A78BFA")
        self.chat_box.tag_config("name", foreground="#67E8F9")
        self.chat_box.tag_config("message", foreground="#F1F5F9")

        self.input_bar = ctk.CTkFrame(
            self.chat_frame, fg_color="#151F33", corner_radius=15
        )
        self.input_bar.grid(row=2, column=0, sticky="ew", pady=(12, 0))
        self.input_bar.grid_columnconfigure(0, weight=1)

        self.message_entry = ctk.CTkEntry(
            self.input_bar, height=44, fg_color="#0B1220",
            border_color="#34415E", placeholder_text=""
        )
        self.message_entry.grid(
            row=0, column=0, sticky="ew", padx=(10, 8), pady=10
        )
        self.message_entry.bind("<Return>", lambda _event: self.send_message())

        self.send_button = ctk.CTkButton(
            self.input_bar, text="", width=125, height=44,
            fg_color=self.accent, text_color="#101020",
            command=self.send_message
        )
        self.send_button.grid(row=0, column=1, padx=(0, 10), pady=10)

        self.reconnect_button = ctk.CTkButton(
            self.chat_frame, text="", width=145, height=30,
            fg_color="#293650", command=self.reconnect
        )
        self.reconnect_button.grid(row=3, column=0, sticky="e", pady=(8, 0))

    def build_settings(self):
        self.settings = ctk.CTkFrame(
            self, fg_color="#111827", corner_radius=0, height=60
        )
        self.settings.grid(row=2, column=0, sticky="ew")
        self.settings.grid_propagate(False)

        self.settings_caption = ctk.CTkLabel(
            self.settings, text="✧  WINTER SETTINGS  ✧",
            text_color="#91A8D8", font=ctk.CTkFont(size=10, weight="bold")
        )
        self.settings_caption.pack(side="right", padx=(4, 14))

        self.language_label = ctk.CTkLabel(
            self.settings, text="", text_color="#B8C4DA"
        )
        self.language_label.pack(side="left", padx=(15, 5), pady=12)

        self.language_menu = ctk.CTkOptionMenu(
            self.settings, values=list(LANGUAGES.keys()),
            width=125, command=self.change_language,
            fg_color="#293650", button_color="#3A4B6B"
        )
        self.language_menu.set(self.language)
        self.language_menu.pack(side="left", padx=5)

        self.theme_label = ctk.CTkLabel(
            self.settings, text="", text_color="#B8C4DA"
        )
        self.theme_label.pack(side="left", padx=(12, 5))

        self.theme_menu = ctk.CTkOptionMenu(
            self.settings,
            values=["Фіолетовий", "Блакитний", "Rainbow"],
            width=125, command=self.change_theme,
            fg_color="#293650", button_color="#3A4B6B"
        )
        self.theme_menu.set(self.theme_choice)
        self.theme_menu.pack(side="left", padx=5)

        self.font_label = ctk.CTkLabel(
            self.settings, text="", text_color="#B8C4DA"
        )
        self.font_label.pack(side="left", padx=(12, 4))

        self.font_slider = ctk.CTkSlider(
            self.settings, from_=12, to=20, number_of_steps=8,
            width=100, command=self.change_font,
            progress_color=self.accent, button_color=self.accent
        )
        self.font_slider.set(self.font_size)
        self.font_slider.pack(side="left", padx=4)

        self.clear_button = ctk.CTkButton(
            self.settings, text="", width=110,
            fg_color="transparent", border_width=1,
            border_color="#34415E", command=self.clear_chat
        )
        self.clear_button.pack(side="right", padx=12)

    def refresh_language(self):
        self.title("LogiTalk Christmas")
        self.subtitle.configure(text=self.tr("subtitle"))
        self.login_title.configure(text=self.tr("login"))
        self.login_hint.configure(text=self.tr("hint"))
        self.name_entry.configure(placeholder_text=self.tr("nickname"))
        self.join_button.configure(text=self.tr("join"))
        self.room_label.configure(text="❄  " + self.tr("room") + "  🎄")
        self.message_entry.configure(placeholder_text=self.tr("message"))
        self.send_button.configure(text=self.tr("send"))
        self.language_label.configure(text=self.tr("language"))
        self.theme_label.configure(text=self.tr("theme"))
        self.font_label.configure(text=self.tr("font"))
        self.clear_button.configure(text=self.tr("clear"))
        self.reconnect_button.configure(text=self.tr("reconnect"))
        self.set_status(self.chat_client.connected)

    def change_language(self, value):
        self.language = value
        self.refresh_language()

    def change_theme(self, value):
        self.theme_choice = value
        if self.rainbow_job:
            self.after_cancel(self.rainbow_job)
            self.rainbow_job = None

        if value == "Фіолетовий":
            self.accent = "#A78BFA"
        elif value == "Блакитний":
            self.accent = "#22D3EE"
        else:
            self.rainbow_step()
            return
        self.apply_accent()

    def rainbow_step(self):
        """Плавний перехід кольорів по всьому спектру."""
        if self.theme_choice != "Rainbow":
            return

        r, g, b = colorsys.hsv_to_rgb(self.rainbow_hue, 0.72, 1.0)
        self.accent = f"#{int(r * 255):02X}{int(g * 255):02X}{int(b * 255):02X}"
        self.rainbow_hue = (self.rainbow_hue + 0.0003) % 1.0

        self.apply_accent()
        self.rainbow_job = self.after(20, self.rainbow_step)
    def apply_accent(self):
        self.logo.configure(text_color=self.accent)
        self.login_frame.configure(border_color=self.accent)
        self.join_button.configure(fg_color=self.accent)
        self.send_button.configure(fg_color=self.accent)
        self.font_slider.configure(
            progress_color=self.accent, button_color=self.accent
        )
        self.festive_banner.configure(text_color=self.accent)
        self.login_decoration.configure(text_color=self.accent)
        self.room_label.configure(text_color=self.accent)
        self.settings_caption.configure(text_color=self.accent)

    def change_font(self, value):
        self.font_size = int(value)
        self.chat_box.configure(
            font=ctk.CTkFont("Arial", self.font_size)
        )

    def set_status(self, connected, connecting=False):
        if connecting:
            text, color = self.tr("connecting"), "#F59E0B"
        elif connected:
            text, color = "● " + self.tr("online"), "#34D399"
        else:
            text, color = "● " + self.tr("offline"), "#FB7185"
        self.status.configure(text=text, text_color=color)

    def login(self):
        name = self.name_entry.get().strip()

        if not name:
            self.add_system(self.tr("empty_name"))
            return

        self.username = name[:24]

        self.login_frame.grid_forget()
        self.chat_frame.grid(
            row=1, column=0, sticky="nsew", padx=22, pady=18
        )

        self.add_system(self.tr("welcome"))
        self.connect_server()

    def connect_server(self):
        if not self.username:
            return

        self.set_status(False, connecting=True)

        threading.Thread(
            target=self.chat_client.connect,
            args=(self.username,),
            daemon=True
        ).start()

    def reconnect(self):
        if not self.username:
            return

        self.connect_server()

    def send_message(self):
        message = self.message_entry.get().strip()
        if not message:
            return
        if not self.chat_client.connected:
            self.add_system(self.tr("not_connected"))
            return
        if self.chat_client.send_message(message):
            self.message_entry.delete(0, "end")

    def _network_event(self, event):
        """Передає події з мережевого потоку до головного потоку вікна."""
        self.after(0, lambda data=event: self._handle_network_event(data))

    def _handle_network_event(self, event):
        kind, payload = event

        if kind == "message":
            stamp, username, message = payload
            self.add_message(f"[{stamp}]  {username}: {message}")
        elif kind == "join":
            self.add_system(f"{payload} приєднався до чату.")
        elif kind == "system":
            self.set_status(True)
            self.add_system(payload)
        elif kind == "error":
            self.set_status(False)
            self.add_system(f"{self.tr('server_error')}: {payload}")
        elif kind == "disconnected":
            self.set_status(False)
            self.add_system("З'єднання із сервером втрачено.")

    def add_message(self, text):
        self.chat_box.configure(state="normal")
        self.chat_box.insert("end", text + "\n", "message")
        self.chat_box.configure(state="disabled")
        self.chat_box.see("end")

    def add_system(self, text):
        if not hasattr(self, "chat_box"):
            return
        stamp = datetime.now().strftime("%H:%M")
        self.chat_box.configure(state="normal")
        self.chat_box.insert(
            "end", f"[{stamp}]  ✦ {text}\n\n", "system"
        )
        self.chat_box.configure(state="disabled")
        self.chat_box.see("end")

    def clear_chat(self):
        self.chat_box.configure(state="normal")
        self.chat_box.delete("1.0", "end")
        self.chat_box.configure(state="disabled")

    def animate_open(self):
        self.open_step += 1
        steps = 28
        t = min(self.open_step / steps, 1)
        # Пружинний ефект появи вікна.
        c1, c3 = 1.70158, 2.70158
        eased = 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        if self.open_step == 1:
            self.final_width = min(1000, screen_w - 80)
            self.final_height = min(700, screen_h - 100)

        width = int(430 + (self.final_width - 430) * eased)
        height = int(310 + (self.final_height - 310) * eased)
        x = max(0, (screen_w - width) // 2)
        y = max(0, (screen_h - height) // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        if self.open_step < steps:
            self.after(14, self.animate_open)
        else:
            self.geometry(
                f"{self.final_width}x{self.final_height}+{x}+{y}"
            )

    def close_app(self):
        if self.rainbow_job:
            self.after_cancel(self.rainbow_job)
        self.chat_client.disconnect()
        self.destroy()


if __name__ == "__main__":
    app = ChristmasLogiTalk()
    app.mainloop()
