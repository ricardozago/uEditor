import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog
import webbrowser
import pyperclip

class GuiManager:
    def __init__(self, gui_queue):
        self.root = tk.Tk()
        self.root.withdraw()
        self.queue = gui_queue

    def process_queue(self):
        try:
            while True:
                task = self.queue.get_nowait()
                task()
        except Exception:
            pass
        self.root.after(100, self.process_queue)

    def show_about_window(self):
        window = tk.Toplevel(self.root)
        window.title("About uEditor")
        window.geometry("300x150")

        label = tk.Label(window, text="uEditor - A Clipboard Manager")
        label.pack(pady=10)

        link = tk.Label(window, text="ricardoz.blogspot.com", fg="blue", cursor="hand2")
        link.pack()
        link.bind("<Button-1>", lambda e: webbrowser.open_new("http://ricardoz.blogspot.com"))

        close_button = tk.Button(window, text="Close", command=window.destroy)
        close_button.pack(pady=10)

    def show_editor_window(self):
        window = tk.Toplevel(self.root)
        window.title("Edit Text")
        window.geometry("400x300")

        text_area = scrolledtext.ScrolledText(window, wrap=tk.WORD)
        text_area.pack(pady=10, padx=10, expand=True, fill='both')
        text_area.insert(tk.INSERT, pyperclip.paste())

        def save_and_close():
            pyperclip.copy(text_area.get("1.0", "end-1c"))
            window.destroy()

        save_button = tk.Button(window, text="Save to Clipboard", command=save_and_close)
        save_button.pack(pady=5)

        close_button = tk.Button(window, text="Close", command=window.destroy)
        close_button.pack()

    def show_clipboard_content(self):
        messagebox.showinfo("Clipboard Content", pyperclip.paste())

    def save_as(self):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if filepath:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(pyperclip.paste())

    def run(self):
        self.process_queue()
        self.root.mainloop()

    def close(self):
        self.root.destroy()
