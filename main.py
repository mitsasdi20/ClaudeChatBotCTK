import customtkinter as ctk
import anthropic
import threading

# --------------------------------------------------------------------------------------------------------------------#

class ChatApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("Claude AI ChatBot (By Mitsasdi20)")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        self.client = anthropic.Anthropic()
        self.MODEL = "claude-sonnet-5-5"
        self.messages = []
        self.Personas = {
            "Happy": "You are a happy helper bot to solve problems or to just talk. You have to answear in English without saying a lot of thinks that is not needed. Try to not spend so much tokens!",
            "Serious": "You are a serious helper bot. You have to answear seriously and with simple words. You musn`t use too much emojis or weird symbols. You have to answear in English"
        }
        self.segmented = ctk.CTkSegmentedButton(
            self,
            values=["Dark", "Light"],
            command=self.on_select
        )
        self.segmented.set("Dark")
        self.segmented.place(x=555, y=10)
        self.geometry("650x800")
        self.bind('<Return>', self.send)

#-------widgets
        self.seg_sys = ctk.CTkSegmentedButton(
            self,
            values=list(self.Personas),
        )
        self.seg_sys.set("Happy")
        self.seg_sys.pack(pady=10)

        self.chat = ctk.CTkTextbox(
            self,
            width=500,
            height=530,
        )
        self.chat.pack(padx=10, pady=10)

        self.ent_msg = ctk.CTkEntry(
            self,
            placeholder_text="Type a message to send",
            width=450,
        )
        self.ent_msg.pack(padx=10, pady=10)

        self.btn_send = ctk.CTkButton(
            self,
            text="Send",
            command=self.send,
        )
        self.btn_send.pack(padx=10, pady=10)

        self.btn_clear = ctk.CTkButton(
            self,
            text="Clear",
            command=self.clear,
        )
        self.btn_clear.pack(pady=10)
        self.mainloop()

#------- defs / no more widgets!
    def on_select(self, value):
        ctk.set_appearance_mode(value)

    def stream(self, ai):
        with self.client.messages.stream(model=self.MODEL, max_tokens=1000, system=ai, messages=self.messages) as s:
            for words in s.text_stream:
                self.after(0, self.add, words)
                self.btn_send.configure(state="enabled", text="Send")

    def add(self, text):
        self.chat.insert("end", text)

    def send(self, event=None):
        question=self.ent_msg.get()
        if question == 'exit':
            self.quit()
        else:
            self.ent_msg.delete(0, "end")
            self.add(f"\n User: {question}\n")
            self.messages.append({"role": "user", "content": question})
            self.add(f"Bot ({self.seg_sys.get()}):")
            self.btn_send.configure(state="disabled", text="Claude is thinking...")
            threading.Thread(target=self.stream, args=(self.Personas[self.seg_sys.get()],), daemon=True).start()

    def clear(self):
        self.ent_msg.delete(0, "end")
        self.chat.delete("1.0", "end")
        self.messages.clear()
        self.btn_send.configure(state="normal", text="Send")

app = ChatApp()

