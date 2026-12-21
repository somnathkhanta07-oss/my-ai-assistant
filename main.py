
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.metrics import dp

Window.clearcolor = (0.055, 0.055, 0.09, 1)

class MyAI(App):

    def build(self):
        self.title = "MY AI"
        root = BoxLayout(orientation="vertical",
                         padding=dp(12), spacing=dp(10))

        header = Label(
            text="[b]MY AI[/b]\n[color=aa88ff]Personal AI Assistant[/color]",
            markup=True, size_hint_y=None, height=dp(75),
            font_size="22sp"
        )
        root.add_widget(header)

        self.chat = BoxLayout(
            orientation="vertical",
            size_hint_y=None, spacing=dp(12),
            padding=dp(8)
        )
        self.chat.bind(minimum_height=self.chat.setter("height"))

        scroll = ScrollView()
        scroll.add_widget(self.chat)
        root.add_widget(scroll)

        bottom = BoxLayout(size_hint_y=None,
                           height=dp(55), spacing=dp(8))

        self.message = TextInput(
            hint_text="Message your AI...",
            multiline=False,
            background_color=(0.13, 0.13, 0.20, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(0.7, 0.5, 1, 1)
        )
        self.message.bind(on_text_validate=self.send)

        send = Button(
            text="SEND",
            size_hint_x=None, width=dp(85),
            background_color=(0.42, 0.25, 0.85, 1)
        )
        send.bind(on_press=self.send)

        bottom.add_widget(self.message)
        bottom.add_widget(send)
        root.add_widget(bottom)

        self.add_reply("Hello! I am your MY AI Assistant.")
        return root

    def add_reply(self, text):
        label = Label(
            text=text,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            halign="left",
            valign="middle"
        )
        label.bind(width=lambda obj, w: setattr(
            obj, "text_size", (w, None)))
        label.bind(texture_size=lambda obj, size: setattr(
            obj, "height", size[1] + dp(18)))
        self.chat.add_widget(label)

    def send(self, *args):
        text = self.message.text.strip()
        if not text:
            return

        self.add_reply("You: " + text)
        self.message.text = ""

        if text.lower() in ("hello", "hi"):
            answer = "Hello! How can I help you?"
        elif "name" in text.lower():
            answer = "I am MY AI Assistant."
        else:
            answer = "I received your message! My AI Brain is coming soon."

        self.add_reply("MY AI: " + answer)

MyAI().run()
