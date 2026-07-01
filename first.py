from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


# ---------------- Welcome Screen ----------------
class WelcomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", spacing=20, padding=40)

        title = Label(text="Welcome to My App", font_size=32)

        btn = Button(text="Start", size_hint=(1, 0.2))
        btn.bind(on_press=self.next_screen)

        layout.add_widget(title)
        layout.add_widget(btn)

        self.add_widget(layout)

    def next_screen(self, instance):
        self.manager.current = "name"


# ---------------- Name Screen ----------------
class NameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", spacing=20, padding=40)

        layout.add_widget(Label(text="Enter Your Name", font_size=28))

        self.name_input = TextInput(multiline=False, hint_text="Your Name")
        layout.add_widget(self.name_input)

        btn = Button(text="Next", size_hint=(1, 0.2))
        btn.bind(on_press=self.next_screen)

        layout.add_widget(btn)

        self.add_widget(layout)

    def next_screen(self, instance):
        self.manager.get_screen("age").username = self.name_input.text
        self.manager.current = "age"


# ---------------- Age Screen ----------------
class AgeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.username = ""

        layout = BoxLayout(orientation="vertical", spacing=20, padding=40)

        layout.add_widget(Label(text="Enter Your Age", font_size=28))

        self.age_input = TextInput(
            multiline=False,
            input_filter="int",
            hint_text="Age"
        )

        layout.add_widget(self.age_input)

        btn = Button(text="Check", size_hint=(1, 0.2))
        btn.bind(on_press=self.check_age)

        layout.add_widget(btn)

        self.add_widget(layout)

    def check_age(self, instance):
        if self.age_input.text == "":
            return

        age = int(self.age_input.text)

        result = self.manager.get_screen("result")
        result.username = self.username
        result.age = age
        result.update_result()

        self.manager.current = "result"


# ---------------- Result Screen ----------------
class ResultScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical", spacing=20, padding=40)

        self.result_label = Label(font_size=24)

        layout.add_widget(self.result_label)

        self.add_widget(layout)

        self.username = ""
        self.age = 0

    def update_result(self):
        if self.age >= 18:
            self.result_label.text = (
                f"Welcome {self.username}!\n\n"
                "You are 18 or above.\n"
                "You are Eligible!"
            )
        else:
            self.result_label.text = (
                f"Sorry {self.username}!\n\n"
                "You are below 18.\n"
                "Not Eligible!"
            )


# ---------------- App ----------------
class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(WelcomeScreen(name="welcome"))
        sm.add_widget(NameScreen(name="name"))
        sm.add_widget(AgeScreen(name="age"))
        sm.add_widget(ResultScreen(name="result"))
        return sm


if __name__ == "__main__":
    MyApp().run()