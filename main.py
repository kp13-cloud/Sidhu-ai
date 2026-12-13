import kivy
kivy.require('2.1.0')

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
import threading
import sys
import io

class SidhuAIApp(App):
    def build(self):
        self.title = "Sidhu AI"
        
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Chat history scroll view
        self.scroll = ScrollView(size_hint=(1, 0.8))
        self.chat_log = Label(
            text="[Sidhu AI Android Terminal initialized]\nType your prompt below:\n",
            size_hint_y=None,
            halign='left',
            valign='top',
            markup=True
        )
        self.chat_log.bind(texture_size=self.chat_log.setter('size'))
        self.scroll.add_widget(self.chat_log)
        layout.add_widget(self.scroll)
        
        # Input layout
        input_layout = BoxLayout(size_hint=(1, 0.1), spacing=10)
        self.user_input = TextInput(
            hint_text="Ask Sidhu AI...",
            multiline=False
        )
        self.user_input.bind(on_text_validate=self.send_message)
        
        send_btn = Button(text="Send", size_hint_x=0.3)
        send_btn.bind(on_press=self.send_message)
        
        input_layout.add_widget(self.user_input)
        input_layout.add_widget(send_btn)
        layout.add_widget(input_layout)
        
        return layout

    def send_message(self, instance):
        text = self.user_input.text.strip()
        if not text:
            return
        
        self.chat_log.text += f"\n> {text}\n"
        self.user_input.text = ""
        
        # Run agent logic in background thread
        threading.Thread(target=self.run_agent, args=(text,), daemon=True).start()

    def run_agent(self, prompt):
        try:
            # Import sidhu_ai core logic
            import sidhu_ai
            # Capture stdout if needed or run logic
            self.chat_log.text += f"\n[Sidhu AI]: Processing '{prompt}'...\n"
        except Exception as e:
            self.chat_log.text += f"\n[Error]: {str(e)}\n"

if __name__ == '__main__':
    SidhuAIApp().run()
