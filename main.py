from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class MyApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        title = Label(
            text="Welcome to My App",
            font_size=26
        )

        button = Button(
            text="Click Here",
            font_size=22
        )

        self.message = Label(
            text="Your App is Ready!"
        )

        button.bind(on_press=self.clicked)

        layout.add_widget(title)
        layout.add_widget(button)
        layout.add_widget(self.message)

        return layout

    def clicked(self, instance):
        self.message.text = "Button Clicked!"

MyApp().run()
