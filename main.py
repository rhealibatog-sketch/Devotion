import kivy.app
import kivy.uix.boxlayout
import kivy.uix.label
import kivy.uix.button
import kivy.uix.popup
import kivy.uix.scrollview
import kivy.uix.textinput
import kivy.uix.image
import kivy.uix.filechooser
import kivy.graphics
import kivy.core.window
import kivy.clock

kivy.core.window.Window.clearcolor = (0.98, 0.98, 0.98, 1)
kivy.core.window.Window.size = (400, 700)

users = {}


def is_valid_email(email):
    if " " in email:
        return False
    if "@" not in email or "." not in email:
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    if "." not in parts[1]:
        return False
    return True


class Card(kivy.uix.boxlayout.BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.padding = [20, 20, 20, 20]
        with self.canvas.before:
            kivy.graphics.Color(1, 1, 1, 1)
            self.rect = kivy.graphics.RoundedRectangle(radius=[15])
            kivy.graphics.Color(1, 1, 1, 1)
            kivy.graphics.RoundedRectangle(radius=[15])
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class DailyDevotionApp(kivy.app.App):
    BUTTON_HEIGHT = 45
    BUTTON_SIZE_HINT = (1, None)

    def build(self):
        return self.login_screen()

    def login_screen(self):
        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=[30, 50, 30, 50], spacing=15)

        title = kivy.uix.label.Label(text="Login", font_size=32, bold=True, color=(0.2, 0.2, 0.3, 1),
                                     size_hint=(1, 0.15), halign="center", valign="middle")

        subtitle = kivy.uix.label.Label(text="Access your Daily Devotion", font_size=14, color=(0.5, 0.5, 0.6, 1),
                                        size_hint=(1, 0.05), halign="center", valign="middle")

        inputs_container = kivy.uix.boxlayout.BoxLayout(orientation="vertical", spacing=12, size_hint=(1, 0.4))

        self.username = kivy.uix.textinput.TextInput(
            hint_text="Email Address",
            multiline=False,
            size_hint=(1, None),
            height=50,
            background_color=(1, 1, 1, 1),
            foreground_color=(0.3, 0.3, 0.3, 1),
            padding=[15, 12, 15, 12],
            font_size=15
        )

        password_container = kivy.uix.boxlayout.BoxLayout(size_hint=(1, None), height=50, spacing=5)
        self.password = kivy.uix.textinput.TextInput(
            hint_text="Password",
            password=True,
            multiline=False,
            size_hint=(0.85, 1),
            background_color=(1, 1, 1, 1),
            foreground_color=(0.3, 0.3, 0.3, 1),
            padding=[15, 12, 15, 12],
            font_size=15
        )
        eye_btn = kivy.uix.button.Button(
            text="👁️",
            size_hint=(0.15, 1),
            background_color=(0.95, 0.95, 0.95, 1),
            background_normal='',
            color=(0.4, 0.4, 0.5, 1)
        )
        eye_btn.bind(on_press=self.toggle_password)
        password_container.add_widget(self.password)
        password_container.add_widget(eye_btn)

        inputs_container.add_widget(self.username)
        inputs_container.add_widget(password_container)

        buttons_container = kivy.uix.boxlayout.BoxLayout(orientation="vertical", spacing=12, size_hint=(1, 0.2))

        login_btn = kivy.uix.button.Button(
            text="Login",
            background_color=(0.3, 0.55, 0.85, 1),
            background_normal='',
            size_hint=self.BUTTON_SIZE_HINT,
            height=self.BUTTON_HEIGHT,
            font_size=16,
            bold=True,
            color=(1, 1, 1, 1)
        )

        register_screen_btn = kivy.uix.button.Button(
            text="Create Account",
            background_color=(0.9, 0.9, 0.95, 1),
            background_normal='',
            size_hint=self.BUTTON_SIZE_HINT,
            height=self.BUTTON_HEIGHT,
            font_size=15,
            color=(0.3, 0.55, 0.85, 1)
        )

        buttons_container.add_widget(login_btn)
        buttons_container.add_widget(register_screen_btn)

        demo_label = kivy.uix.label.Label(
            text="Demo credentials: user@example.com / password123",
            color=(0.6, 0.6, 0.7, 1),
            size_hint=(1, 0.1),
            font_size=11,
            halign="center"
        )

        self.login_result = kivy.uix.label.Label(
            text="",
            color=(0.8, 0.3, 0.3, 1),
            size_hint=(1, 0.1),
            font_size=13,
            halign="center"
        )

        login_btn.bind(on_press=self.login_user)
        register_screen_btn.bind(on_press=self.register_screen)

        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(inputs_container)
        layout.add_widget(buttons_container)
        layout.add_widget(demo_label)
        layout.add_widget(self.login_result)

        return layout

    def toggle_password(self, instance):
        self.password.password = not self.password.password

    def register_screen(self, instance=None):
        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=[30, 40, 30, 40], spacing=12)

        title = kivy.uix.label.Label(text="Create Account", font_size=28, bold=True, color=(0.2, 0.2, 0.3, 1),
                                     size_hint=(1, 0.1), halign="center", valign="middle")

        scroll = kivy.uix.scrollview.ScrollView(size_hint=(1, 0.7), do_scroll_x=False)
        form_layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", spacing=12, size_hint_y=None)
        form_layout.bind(minimum_height=form_layout.setter('height'))

        self.first_name = kivy.uix.textinput.TextInput(
            hint_text="First Name",
            multiline=False,
            size_hint=(1, None),
            height=48,
            background_color=(1, 1, 1, 1),
            padding=[15, 12, 15, 12],
            font_size=15,
            foreground_color=(0.3, 0.3, 0.3, 1)
        )
        self.middle_name = kivy.uix.textinput.TextInput(
            hint_text="Middle Name (Optional)",
            multiline=False,
            size_hint=(1, None),
            height=48,
            background_color=(1, 1, 1, 1),
            padding=[15, 12, 15, 12],
            font_size=15,
            foreground_color=(0.3, 0.3, 0.3, 1)
        )
        self.last_name = kivy.uix.textinput.TextInput(
            hint_text="Last Name",
            multiline=False,
            size_hint=(1, None),
            height=48,
            background_color=(1, 1, 1, 1),
            padding=[15, 12, 15, 12],
            font_size=15,
            foreground_color=(0.3, 0.3, 0.3, 1)
        )
        self.reg_email = kivy.uix.textinput.TextInput(
            hint_text="Email Address",
            multiline=False,
            size_hint=(1, None),
            height=48,
            background_color=(1, 1, 1, 1),
            padding=[15, 12, 15, 12],
            font_size=15,
            foreground_color=(0.3, 0.3, 0.3, 1)
        )

        password_container = kivy.uix.boxlayout.BoxLayout(size_hint=(1, None), height=48, spacing=5)
        self.reg_password = kivy.uix.textinput.TextInput(
            hint_text="Password",
            password=True,
            multiline=False,
            size_hint=(0.85, 1),
            background_color=(1, 1, 1, 1),
            padding=[15, 12, 15, 12],
            font_size=15,
            foreground_color=(0.3, 0.3, 0.3, 1)
        )
        eye_btn = kivy.uix.button.Button(
            text="👁️",
            size_hint=(0.15, 1),
            background_color=(0.95, 0.95, 0.95, 1),
            color=(0.4, 0.4, 0.5, 1)
        )
        eye_btn.bind(on_press=self.toggle_reg_password)
        password_container.add_widget(self.reg_password)
        password_container.add_widget(eye_btn)

        form_layout.add_widget(self.first_name)
        form_layout.add_widget(self.middle_name)
        form_layout.add_widget(self.last_name)
        form_layout.add_widget(self.reg_email)
        form_layout.add_widget(password_container)

        scroll.add_widget(form_layout)

        register_btn = kivy.uix.button.Button(
            text="Register",
            background_color=(0.3, 0.55, 0.85, 1),
            size_hint=self.BUTTON_SIZE_HINT,
            height=self.BUTTON_HEIGHT,
            font_size=16,
            bold=True,
            color=(1, 1, 1, 1)
        )
        login_screen_btn = kivy.uix.button.Button(
            text="Back to Login",
            background_color=(0.9, 0.9, 0.95, 1),
            size_hint=self.BUTTON_SIZE_HINT,
            height=self.BUTTON_HEIGHT,
            font_size=14,
            color=(0.3, 0.55, 0.85, 1)
        )

        self.register_result = kivy.uix.label.Label(text="", color=(0.8, 0.3, 0.3, 1), size_hint=(1, 0.08),
                                                    font_size=13, halign="center")

        register_btn.bind(on_press=self.register_user)
        login_screen_btn.bind(on_press=self.back_to_login)

        layout.add_widget(title)
        layout.add_widget(scroll)
        layout.add_widget(register_btn)
        layout.add_widget(login_screen_btn)
        layout.add_widget(self.register_result)

        self.root.clear_widgets()
        self.root.add_widget(layout)

    def toggle_reg_password(self, instance):
        self.reg_password.password = not self.reg_password.password

    def back_to_login(self, instance=None):
        self.root.clear_widgets()
        self.root.add_widget(self.login_screen())

    def register_user(self, instance):
        fname = self.first_name.text.strip()
        mname = self.middle_name.text.strip()
        lname = self.last_name.text.strip()
        email = self.reg_email.text.strip()
        pwd = self.reg_password.text.strip()

        if not fname or not lname:
            self.register_result.text = "First and Last name are required"
            return
        if not is_valid_email(email):
            self.register_result.text = "Invalid email format"
            return
        if len(pwd) < 6:
            self.register_result.text = "Password must be at least 6 characters"
            return
        if not any(char.isdigit() for char in pwd):
            self.register_result.text = "Password must contain a number"
            return
        if email in users:
            self.register_result.text = "Email already registered"
        else:
            users[email] = {
                "password": pwd,
                "first_name": fname,
                "middle_name": mname,
                "last_name": lname,
                "profile_pic": "default_profile.png"
            }
            self.register_result.text = "Registered successfully!"
            self.register_result.color = (0.3, 0.6, 0.3, 1)

    def login_user(self, instance):
        user = self.username.text.strip()
        pwd = self.password.text.strip()

        if not is_valid_email(user):
            self.login_result.text = "Enter a valid email"
            return
        if user not in users:
            self.login_result.text = "Email not registered"
            return
        if users[user]["password"] != pwd:
            self.login_result.text = "Incorrect password"
            return

        self.current_user = user
        self.root.clear_widgets()
        self.root.add_widget(self.main_app())

    def main_app(self):
        self.devotions = [
            {"reference": "John 3:16",
             "verse": "For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life.",
             "command": "Believe in Jesus Christ.", "promise": "Whoever believes will have eternal life.",
             "warning": "Rejecting Christ leads to spiritual death.", "how_to": "Trust Jesus as Lord and Savior."},
            {"reference": "Philippians 4:13", "verse": "I can do all things through Christ which strengtheneth me.",
             "command": "Depend on Christ.", "promise": "Christ gives strength.", "warning": "Self-reliance can fail.",
             "how_to": "Pray and trust Christ daily."},
            {"reference": "Jeremiah 29:11",
             "verse": "For I know the thoughts that I think toward you, saith the Lord, thoughts of peace, and not of evil, to give you an expected end.",
             "command": "Trust God's plan.", "promise": "God gives hope and a future.",
             "warning": "Ignoring God leads to confusion.", "how_to": "Seek God in prayer."},
            {"reference": "Psalm 23:1", "verse": "The Lord is my shepherd; I shall not want.",
             "command": "Follow the Lord.", "promise": "God provides for your needs.",
             "warning": "Without God we are spiritually lost.", "how_to": "Let God guide your life."},
            {"reference": "Matthew 6:33",
             "verse": "But seek ye first the kingdom of God, and his righteousness; and all these things shall be added unto you.",
             "command": "Put God first.", "promise": "God will provide what you need.",
             "warning": "Worldly priorities lead to worry.", "how_to": "Focus on spiritual life."},
            {"reference": "Romans 8:28",
             "verse": "And we know that all things work together for good to them that love God, to them who are the called according to his purpose.",
             "command": "Love God faithfully.", "promise": "God works everything for good.",
             "warning": "Without God life lacks purpose.", "how_to": "Remain faithful to Him."}
        ]

        self.feelings = {
            "Happy": self.devotions,
            "Sad": list(reversed(self.devotions)),
            "Angry": self.devotions[::2],
            "Anxious": self.devotions[1::2],
            "Peaceful": self.devotions
        }

        self.levels = {
            "Level 1": [
                {"verse": "For God so loved the world that he gave his only begotten ____.", "answer": "son"},
                {"verse": "The Lord is my ____; I shall not want.", "answer": "shepherd"},
                {"verse": "Trust in the Lord with all thine ____.", "answer": "heart"}
            ],
            "Level 2": [
                {"verse": "I can do all things through ____ which strengtheneth me.", "answer": "christ"},
                {"verse": "Now ____ is the substance of things hoped for.", "answer": "faith"},
                {"verse": "Lean not unto thine own ____.", "answer": "understanding"}
            ],
            "Level 3": [
                {"verse": "Fear thou not; for I am with ____.", "answer": "thee"},
                {"verse": "All things work together for ____.", "answer": "good"},
                {"verse": "The ____ of the Lord is the beginning of wisdom.", "answer": "fear"}
            ]
        }

        self.game_index = 0
        self.current_level = None

        time_value = int(kivy.clock.Clock.get_boottime() // 60)
        self.current = self.devotions[time_value % len(self.devotions)]

        root = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=[15, 20, 15, 20], spacing=12)

        header_layout = kivy.uix.boxlayout.BoxLayout(size_hint=(1, 0.08), spacing=10)
        header = kivy.uix.label.Label(
            text="Daily Devotion",
            font_size=26,
            bold=True,
            color=(0.2, 0.2, 0.3, 1),
            halign="center",
            valign="middle",
            size_hint=(0.88, 1)
        )
        menu_btn = kivy.uix.button.Button(
            text="Menu",
            size_hint=(0.12, 1),
            background_color=(0.3, 0.55, 0.85, 1),
            font_size=14,
            color=(1, 1, 1, 1),
            bold=True
        )
        menu_btn.bind(on_press=self.show_menu)
        header_layout.add_widget(header)
        header_layout.add_widget(menu_btn)

        self.card = Card(size_hint=(1, 0.55))
        verse_box = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=[10, 15, 10, 15], spacing=10)
        verse_ref = kivy.uix.label.Label(
            text=self.current["reference"],
            font_size=18,
            bold=True,
            color=(0.3, 0.55, 0.85, 1),
            halign="center",
            valign="middle"
        )
        verse_text = kivy.uix.label.Label(
            text=self.current["verse"],
            font_size=16,
            halign="center",
            valign="middle",
            color=(0.3, 0.3, 0.4, 1),
            text_size=(None, None)
        )
        verse_text.bind(size=lambda *x: verse_text.setter("text_size")(verse_text, (verse_text.width, None)))
        verse_box.add_widget(verse_ref)
        verse_box.add_widget(verse_text)
        self.card.add_widget(verse_box)

        feeling_layout = kivy.uix.boxlayout.BoxLayout(size_hint=(1, 0.12), spacing=8)
        feelings = ["Happy", "Sad", "Angry", "Anxious", "Peaceful"]
        feeling_colors = [(0.9, 0.9, 0.95, 1), (0.9, 0.9, 0.95, 1), (0.9, 0.9, 0.95, 1), (0.9, 0.9, 0.95, 1),
                          (0.9, 0.9, 0.95, 1)]

        for idx, f in enumerate(feelings):
            btn = kivy.uix.button.Button(
                text=f,
                size_hint=(0.2, 1),
                background_color=feeling_colors[idx],
                font_size=11,
                bold=True,
                color=(0.3, 0.55, 0.85, 1)
            )
            btn.bind(on_press=lambda x, feeling=f, t=time_value: self.show_feeling_verse(feeling, t))
            feeling_layout.add_widget(btn)

        show_btn = kivy.uix.button.Button(
            text="Read Full Devotion",
            size_hint=self.BUTTON_SIZE_HINT,
            height=48,
            background_color=(0.3, 0.55, 0.85, 1),
            font_size=15,
            bold=True,
            color=(1, 1, 1, 1)
        )
        show_btn.bind(on_press=self.show_devotion)

        game_btn = kivy.uix.button.Button(
            text="Bible Verse Game",
            size_hint=self.BUTTON_SIZE_HINT,
            height=48,
            background_color=(0.9, 0.9, 0.95, 1),
            font_size=15,
            bold=True,
            color=(0.3, 0.55, 0.85, 1)
        )
        game_btn.bind(on_press=self.show_levels)

        logout_btn = kivy.uix.button.Button(
            text="Logout",
            size_hint=self.BUTTON_SIZE_HINT,
            height=45,
            background_color=(0.85, 0.85, 0.9, 1),
            font_size=14,
            color=(0.5, 0.5, 0.6, 1)
        )
        logout_btn.bind(on_press=self.logout)

        root.add_widget(header_layout)
        root.add_widget(self.card)
        root.add_widget(feeling_layout)
        root.add_widget(show_btn)
        root.add_widget(game_btn)
        root.add_widget(logout_btn)

        return root

    def show_menu(self, instance):
        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=20, spacing=12)

        profile_btn = kivy.uix.button.Button(
            text="Profile",
            size_hint=self.BUTTON_SIZE_HINT,
            height=50,
            background_color=(0.3, 0.55, 0.85, 1),
            font_size=15,
            color=(1, 1, 1, 1)
        )
        profile_btn.bind(on_press=self.show_profile)

        account_btn = kivy.uix.button.Button(
            text="Account Settings",
            size_hint=self.BUTTON_SIZE_HINT,
            height=50,
            background_color=(0.9, 0.9, 0.95, 1),
            font_size=15,
            color=(0.3, 0.55, 0.85, 1)
        )
        account_btn.bind(on_press=self.show_account)

        logout_btn = kivy.uix.button.Button(
            text="Logout",
            size_hint=self.BUTTON_SIZE_HINT,
            height=50,
            background_color=(0.85, 0.85, 0.9, 1),
            font_size=15,
            color=(0.5, 0.5, 0.6, 1)
        )
        logout_btn.bind(on_press=self.logout)

        layout.add_widget(profile_btn)
        layout.add_widget(account_btn)
        layout.add_widget(logout_btn)

        popup = kivy.uix.popup.Popup(title="Menu", content=layout, size_hint=(0.7, 0.5))
        popup.open()

    def show_profile(self, instance):
        user_data = users[self.current_user]
        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=20, spacing=15)

        profile_img = kivy.uix.image.Image(
            source=user_data.get("profile_pic", "default_profile.png"),
            size_hint=(1, 0.5)
        )

        name_label = kivy.uix.label.Label(
            text=f"{user_data['first_name']} {user_data['middle_name']} {user_data['last_name']}\n\n{self.current_user}",
            halign="center",
            font_size=14,
            color=(0.3, 0.3, 0.4, 1),
            text_size=(None, None),
            valign="middle"
        )

        change_btn = kivy.uix.button.Button(
            text="Change Picture",
            size_hint=(1, None),
            height=50,
            background_color=(0.3, 0.55, 0.85, 1),
            font_size=14,
            color=(1, 1, 1, 1)
        )

        layout.add_widget(profile_img)
        layout.add_widget(name_label)
        layout.add_widget(change_btn)

        popup = kivy.uix.popup.Popup(title="Profile", content=layout, size_hint=(0.8, 0.8))
        popup.open()

        change_btn.bind(on_press=lambda x: self.change_profile_picture(profile_img, popup))

    def change_profile_picture(self, profile_img_widget, profile_popup):
        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", spacing=10, padding=10)

        filechooser = kivy.uix.filechooser.FileChooserListView(
            path='.',
            filters=['*.png', '*.jpg', '*.jpeg', '*.gif', '*.bmp']
        )

        buttons_layout = kivy.uix.boxlayout.BoxLayout(size_hint=(1, None), height=50, spacing=10)
        select_btn = kivy.uix.button.Button(
            text="Select Picture",
            background_color=(0.3, 0.55, 0.85, 1),
            color=(1, 1, 1, 1)
        )
        cancel_btn = kivy.uix.button.Button(
            text="Cancel",
            background_color=(0.9, 0.9, 0.95, 1),
            color=(0.3, 0.55, 0.85, 1)
        )
        buttons_layout.add_widget(select_btn)
        buttons_layout.add_widget(cancel_btn)

        layout.add_widget(filechooser)
        layout.add_widget(buttons_layout)

        file_popup = kivy.uix.popup.Popup(
            title="Select Profile Picture",
            content=layout,
            size_hint=(0.9, 0.9)
        )
        file_popup.open()

        def select_file(instance):
            if filechooser.selection:
                selected_file = filechooser.selection[0]
                users[self.current_user]["profile_pic"] = selected_file
                profile_img_widget.source = selected_file
                profile_img_widget.reload()
                file_popup.dismiss()
                profile_popup.dismiss()

                success_popup = kivy.uix.popup.Popup(
                    title="Success",
                    content=kivy.uix.label.Label(text="Profile picture updated successfully!",
                                                 color=(0.3, 0.6, 0.3, 1)),
                    size_hint=(0.6, 0.3)
                )
                success_popup.open()
                kivy.clock.Clock.schedule_once(lambda dt: success_popup.dismiss(), 2)

        def cancel_selection(instance):
            file_popup.dismiss()

        select_btn.bind(on_press=select_file)
        cancel_btn.bind(on_press=cancel_selection)

    def show_account(self, instance):
        user_data = users[self.current_user]

        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=20, spacing=15)

        info_text = f"Account Information\n\n"
        info_text += f"First Name: {user_data['first_name']}\n"
        info_text += f"Middle Name: {user_data['middle_name'] or 'N/A'}\n"
        info_text += f"Last Name: {user_data['last_name']}\n"
        info_text += f"Email: {self.current_user}\n"
        info_text += f"Password: {'•' * len(user_data['password'])}"

        info_label = kivy.uix.label.Label(
            text=info_text,
            halign="left",
            valign="top",
            font_size=13,
            color=(0.3, 0.3, 0.4, 1),
            text_size=(None, None)
        )

        layout.add_widget(info_label)

        popup = kivy.uix.popup.Popup(title="Account Settings", content=layout, size_hint=(0.8, 0.6))
        popup.open()

    def get_devotion_text(self):
        d = self.current
        return (
            f"VERSE\n{d['reference']}\n{d['verse']}\n\nGOD'S COMMAND\n{d['command']}\n\nGOD'S PROMISE\n{d['promise']}\n\nGOD'S WARNING\n{d['warning']}\n\nHOW TO DEVOTE\n{d['how_to']}")

    def show_devotion(self, instance):
        text = self.get_devotion_text()
        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=20)
        scroll = kivy.uix.scrollview.ScrollView()
        label = kivy.uix.label.Label(
            text=text,
            size_hint_y=None,
            font_size=15,
            color=(0.3, 0.3, 0.4, 1),
            text_size=(None, None)
        )
        label.bind(width=lambda *x: label.setter("text_size")(label, (label.width, None)))
        label.bind(texture_size=lambda *x: label.setter("height")(label, label.texture_size[1]))
        scroll.add_widget(label)
        close = kivy.uix.button.Button(
            text="Close",
            size_hint=self.BUTTON_SIZE_HINT,
            height=self.BUTTON_HEIGHT,
            background_color=(0.3, 0.55, 0.85, 1),
            color=(1, 1, 1, 1)
        )
        layout.add_widget(scroll)
        layout.add_widget(close)
        popup = kivy.uix.popup.Popup(title="Daily Devotion", content=layout, size_hint=(0.9, 0.85))
        close.bind(on_press=popup.dismiss)
        popup.open()

    def show_feeling_verse(self, feeling, time_value):
        verses = self.feelings[feeling]
        index = time_value % len(verses)
        verse_entry = verses[index]

        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=20, spacing=15)

        feeling_label = kivy.uix.label.Label(
            text=f"{feeling}",
            font_size=22,
            bold=True,
            color=(0.3, 0.55, 0.85, 1),
            size_hint=(1, 0.15),
            halign="center",
            valign="middle"
        )

        verse_label = kivy.uix.label.Label(
            text=f"{verse_entry['reference']}\n\n{verse_entry['verse']}",
            halign="center",
            valign="middle",
            font_size=15,
            color=(0.3, 0.3, 0.4, 1),
            text_size=(None, None)
        )
        verse_label.bind(size=lambda *x: verse_label.setter("text_size")(verse_label, (verse_label.width, None)))

        layout.add_widget(feeling_label)
        layout.add_widget(verse_label)

        close = kivy.uix.button.Button(
            text="Close",
            size_hint=self.BUTTON_SIZE_HINT,
            height=self.BUTTON_HEIGHT,
            background_color=(0.3, 0.55, 0.85, 1),
            color=(1, 1, 1, 1)
        )
        layout.add_widget(close)

        popup = kivy.uix.popup.Popup(title=f"{feeling} Verse", content=layout, size_hint=(0.85, 0.6))
        close.bind(on_press=popup.dismiss)
        popup.open()

    def show_levels(self, instance):
        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", spacing=12, padding=20)

        title_label = kivy.uix.label.Label(
            text="Select Game Level",
            font_size=18,
            bold=True,
            color=(0.3, 0.55, 0.85, 1),
            size_hint=(1, 0.2),
            halign="center",
            valign="middle"
        )
        layout.add_widget(title_label)

        level_colors = [(0.3, 0.55, 0.85, 1), (0.9, 0.9, 0.95, 1), (0.85, 0.85, 0.9, 1)]
        level_text_colors = [(1, 1, 1, 1), (0.3, 0.55, 0.85, 1), (0.3, 0.55, 0.85, 1)]

        for idx, level in enumerate(self.levels.keys()):
            btn = kivy.uix.button.Button(
                text=level,
                size_hint=self.BUTTON_SIZE_HINT,
                height=55,
                background_color=level_colors[idx % len(level_colors)],
                font_size=16,
                bold=True,
                color=level_text_colors[idx % len(level_text_colors)]
            )
            btn.bind(on_press=lambda x, l=level: self.start_game(l))
            layout.add_widget(btn)

        popup = kivy.uix.popup.Popup(title="Bible Verse Game", content=layout, size_hint=(0.8, 0.6))
        popup.open()

    def start_game(self, level):
        self.current_level = level
        self.game_data = self.levels[level]
        self.game_index = 0

        layout = kivy.uix.boxlayout.BoxLayout(orientation="vertical", padding=20, spacing=12)

        level_label = kivy.uix.label.Label(
            text=f"{level}",
            font_size=20,
            bold=True,
            color=(0.3, 0.55, 0.85, 1),
            size_hint=(1, 0.1),
            halign="center",
            valign="middle"
        )

        self.game_label = kivy.uix.label.Label(
            text=self.game_data[self.game_index]["verse"],
            font_size=16,
            halign="center",
            color=(0.3, 0.3, 0.4, 1),
            text_size=(None, None),
            size_hint=(1, 0.3)
        )
        self.game_label.bind(
            size=lambda *x: self.game_label.setter("text_size")(self.game_label, (self.game_label.width, None)))

        self.answer_input = kivy.uix.textinput.TextInput(
            hint_text="Type missing word",
            multiline=False,
            size_hint=(1, 0.12),
            background_color=(1, 1, 1, 1),
            padding=[15, 12, 15, 12],
            font_size=15,
            foreground_color=(0.3, 0.3, 0.3, 1)
        )

        submit_btn = kivy.uix.button.Button(
            text="Submit",
            size_hint=self.BUTTON_SIZE_HINT,
            height=50,
            background_color=(0.3, 0.55, 0.85, 1),
            font_size=15,
            bold=True,
            color=(1, 1, 1, 1)
        )
        submit_btn.bind(on_press=self.check_answer)

        self.result_label = kivy.uix.label.Label(
            text="",
            font_size=14,
            color=(0.3, 0.6, 0.3, 1),
            size_hint=(1, 0.1),
            halign="center"
        )

        exit_btn = kivy.uix.button.Button(
            text="Exit Game",
            size_hint=self.BUTTON_SIZE_HINT,
            height=45,
            background_color=(0.9, 0.9, 0.95, 1),
            font_size=13,
            color=(0.3, 0.55, 0.85, 1)
        )

        layout.add_widget(level_label)
        layout.add_widget(self.game_label)
        layout.add_widget(self.answer_input)
        layout.add_widget(submit_btn)
        layout.add_widget(self.result_label)
        layout.add_widget(exit_btn)

        self.game_popup = kivy.uix.popup.Popup(title=level, content=layout, size_hint=(0.9, 0.75))
        exit_btn.bind(on_press=self.game_popup.dismiss)
        self.game_popup.open()

    def check_answer(self, instance):
        user = self.answer_input.text.lower().strip()
        correct = self.game_data[self.game_index]["answer"]

        if user == correct:
            self.result_label.text = "Correct!"
            self.result_label.color = (0.3, 0.6, 0.3, 1)
        else:
            self.result_label.text = "Try Again"
            self.result_label.color = (0.8, 0.3, 0.3, 1)

        self.game_index += 1

        if self.game_index < len(self.game_data):
            self.game_label.text = self.game_data[self.game_index]["verse"]
            self.answer_input.text = ""
        else:
            self.result_label.text = "Level Complete!"
            self.result_label.color = (0.3, 0.55, 0.85, 1)
            self.answer_input.disabled = True

    def logout(self, instance=None):
        self.root.clear_widgets()
        self.root.add_widget(self.login_screen())


if __name__ == "__main__":
    DailyDevotionApp().run()