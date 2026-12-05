import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label


class Game(BoxLayout):
    def __init__(self, **kw):
        super().__init__(orientation="vertical", padding=20, spacing=10, **kw)
        self.name = TextInput(hint_text="Enter your name", multiline=False)
        self.out = Label(text="")
        btn = Button(text="Play")
        btn.bind(on_press=self.play)
        for w in (self.name, btn, self.out):
            self.add_widget(w)

    def play(self, _):
        user = self.name.text.lower().strip()
        n = random.randint(0, 10)
        msgs = {
            1: "you have passed the first test",
            2: "good you passed the exam",
            3: "nice you win",
        }
        self.out.text = f"welcome {user}, your number {n}\n" + msgs.get(n, "try again later")


class MyApp(App):
    def build(self):
        return Game()


MyApp().run()
