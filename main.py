import customtkinter as ctk
import anthropic
import threading

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

window = ctk.CTk()
window.title("Claude AI ChatBot (By Mitsasdi20)")

def on_select(value):
     ctk.set_appearance_mode(value)

segmented = ctk.CTkSegmentedButton(
    window,
    values=["Dark", "Light"],
    command=on_select
)
segmented.set("Dark")
segmented.place(x=555, y=10)

# --------------------------------------------------------------------------------------------------------------------#

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
Personas = {
    "Happy": "You are a happy helper bot to solve problems or to just talk. You have to answear in English without saying a lot of thinks that is not needed. Try to not spend so much tokens!",
    "Serious": "You are a serious helper bot. You have to answear seriously and with simple words. You musn`t use too much emojis or weird symbols. You have to answear in English"
}
messages = []

def stream(ai):
    with client.messages.stream(model=MODEL, max_tokens=1000, system=ai, messages=messages) as souvlaki:
        for words in souvlaki.text_stream:
            window.after(0, add, words)
            btn_send.configure(state="enabled", text="Send")

def add(text):
    chat.insert("end", text)

def send(event=None):
    question=ent_msg.get()
    if question == 'exit':
        window.quit()
    else:
        ent_msg.delete(0, "end")
        add(f"\n User: {question}\n")
        messages.append({"role": "user", "content": question})
        add(f"Bot ({seg_sys.get()}):")
        btn_send.configure(state="disabled", text="Claude is thinking...")
        threading.Thread(target=stream, args=(Personas[seg_sys.get()],), daemon=True).start()

def clear():
    ent_msg.delete(0, "end")
    chat.delete("1.0", "end")
    messages.clear()
    btn_send.configure(state="normal", text="Send")

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -#

seg_sys = ctk.CTkSegmentedButton(
    window,
    values=list(Personas),
)
seg_sys.set("Happy")
seg_sys.pack(pady=10)

chat = ctk.CTkTextbox(
    window,
    width=500,
    height=530,
)
chat.pack(padx=10, pady=10)

ent_msg = ctk.CTkEntry(
    window,
    placeholder_text="Type a message to send",
    width=450,
)
ent_msg.pack(padx=10, pady=10)

btn_send = ctk.CTkButton(
    window,
    text="Send",
    command=send,
)
btn_send.pack(padx=10, pady=10)

btn_clear = ctk.CTkButton(
    window,
    text="Clear",
    command=clear,
)
btn_clear.pack(pady=10)

# ---------------------------------------------------------------------------------------------------------------------#
window.bind('<Return>', send)
window.geometry("650x800")
window.mainloop()
