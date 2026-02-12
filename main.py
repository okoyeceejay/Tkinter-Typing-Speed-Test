import tkinter as tk
import time

SAMPLE_TEXT = (
    "The quick brown fox jumps over the lazy dog. "
    "Typing fast and accurately is a useful skill."
)

class TypingSpeedApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Typing Speed Test")
        self.geometry("700x400")

        self.start_time = None

        self.build_ui()

    def build_ui(self):
        tk.Label(
            self,
            text="Type the text below as fast as you can:",
            font=("Arial", 14)
        ).pack(pady=10)

        self.sample_label = tk.Label(
            self,
            text=SAMPLE_TEXT,
            wraplength=650,
            font=("Arial", 12),
            bg="#f0f0f0",
            padx=10,
            pady=10
        )
        self.sample_label.pack(pady=10)

        self.text_box = tk.Text(self, height=5, font=("Arial", 12))
        self.text_box.pack(pady=10)
        self.text_box.bind("<KeyRelease>", self.check_input)

        self.start_btn = tk.Button(
            self,
            text="Start Test",
            command=self.start_test
        )
        self.start_btn.pack(pady=5)

        self.result_label = tk.Label(
            self,
            text="",
            font=("Arial", 14),
            fg="blue"
        )
        self.result_label.pack(pady=10)

    def start_test(self):
        self.text_box.delete("1.0", tk.END)
        self.text_box.focus()
        self.start_time = time.time()
        self.result_label.config(text="Typing...")

        # End test after 60 seconds
        self.after(60000, self.end_test)
    
    def check_input(self, *_):
        if not self.start_time:
            return

        typed_text = self.text_box.get("1.0", tk.END).strip()
        if len(typed_text) >= len(SAMPLE_TEXT):
            self.end_test()

    def end_test(self):
        if not self.start_time:
            return

        elapsed_time = time.time() - self.start_time
        typed_text = self.text_box.get("1.0", tk.END).strip()

        words = len(typed_text.split())
        wpm = round((words / elapsed_time) * 60)

        self.result_label.config(
            text=f"Time: {int(elapsed_time)}s | Words: {words} | WPM: {wpm}"
        )

        self.start_time = None

if __name__ == "__main__":
    TypingSpeedApp().mainloop()
