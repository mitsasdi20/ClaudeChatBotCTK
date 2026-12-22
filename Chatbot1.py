import customtkinter as ctk
import anthropic
import threading

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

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
segmented.place(x=705, y=10)


# --------------------------------------------------------------------------------------------------------------------#

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
# SYSTEM = "Εισαι ενας φιλικος ..." #Να το δωσω οδηγειες, σε λιγο
Personas = {
    "Happy": "Είσαι ενας χαρούμενος βοηθός για να λύσουμε τα προβλήματα που σε ρωτάνε. Πρέπει να απαντάς στα Ελληνικα χωρίς να λές πολλα λόγια εκτός εαν πρέπει να εξυγήσεις κάτι. Όταν πρέπει να εξηγήσεις κάτι Θα το εξηγείς με απλα λόγια ώστε να το καταλάβουμε.",
    "Serious": "Είσαι ενας σοβαρός βοηθός, πρέπει να απαντάς αντικειμενικα και με απλα λόγια. ΔΕΝ πρέπει να χρησημοποιεις emoji και περίεργα σύμβολα. Θα απαντάς σοβαρα και θα εξηγείς κάθε λεπτομέρια χωρίς να λές πολλα λόγια"
}
messages = []


def stream(ai):
    with client.messages.stream(model=MODEL, max_tokens=1000, system=ai, messages=messages) as souvlaki:
        for words in souvlaki.text_stream:
            window.after(0, add, words)
            btn_send.configure(state="enabled", text="Send")

def add(text):
    chat.insert("end", text)

def send():
    question=ent_msg.get()
    ent_msg.delete(0, "end")
    add(f"\n User: {question}\n")
    messages.append({"role": "user", "content": question})
    add(f"Bot ({seg_sys.get()}):")
    btn_send.configure(state="disabled", text="Claude is thinking...")
    threading.Thread(target=stream, args=(Personas[seg_sys.get()],), daemon=True).start()

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -#

seg_sys = ctk.CTkSegmentedButton(
    window,
    values=list(Personas),
)
seg_sys.set("Happy")
seg_sys.pack(padx=10, pady=10)

chat = ctk.CTkTextbox(
    window,
    width=500,
    height=530,
    # warp="word",
)
chat.pack(padx=10, pady=10)

ent_msg = ctk.CTkEntry(
    window,
    placeholder_text="Type a message to send",
    width=400,
)
ent_msg.pack(padx=10, pady=10)

btn_send = ctk.CTkButton(
    window,
    text="Send",
    command=send,
)
btn_send.pack(padx=10, pady=10)

# --------------------------------------------------------------------------------------------------------------------#
window.geometry("650x800")
window.mainloop()
