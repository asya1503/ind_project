import tkinter as tk

class RoundButton(tk.Canvas):
    def __init__(self, master, size=170, text="Нажми", command=None,
                 color="#4A90E2", hover_color="#357ABD",
                 press_color="#2C5F8A", text_color="white", **kwargs):
        super().__init__(master, width=size, height=size,
                         highlightthickness=0, bg=master["bg"], **kwargs)
        self.size = size
        self.command = command
        self.color = color
        self.hover_color = hover_color
        self.press_color = press_color

        pad = 3
        self.circle = self.create_oval(
            pad, pad, size - pad, size - pad,
            fill=color, outline="", tags="btn"
        )
        self.text_id = self.create_text(
            size/2, size/2, text=text,
            fill=text_color, font=("Arial", 15, "bold"), tags="btn"
        )

        self.tag_bind("btn", "<ButtonPress-1>", self._on_press)
        self.tag_bind("btn", "<ButtonRelease-1>", self._on_release)
        self.tag_bind("btn", "<Enter>", self._on_enter)
        self.tag_bind("btn", "<Leave>", self._on_leave)

        self._pressed = False

    def _on_enter(self, event):
        if not self._pressed:
            self.itemconfig(self.circle, fill=self.hover_color)

    def _on_leave(self, event):
        if not self._pressed:
            self.itemconfig(self.circle, fill=self.color)
        else:
            self._pressed = False
            self.itemconfig(self.circle, fill=self.color)

    def _on_press(self, event):
        self._pressed = True
        self.itemconfig(self.circle, fill=self.press_color)

    def _on_release(self, event):
        x, y = event.x, event.y
        cx = cy = self.size/2
        r = self.size/2 - 3
        if (x - cx)**2 + (y-cy)**2 <= r**2:
            if self.command:
                self.command()
        self._pressed = False
        self.itemconfig(self.circle, fill=self.hover_color)


def main():
    root = tk.Tk()
    root.title("Кнопка")
    root.geometry("400x700")
    root.configure(bg="#f0f0f0")

    BTN_X, BTN_Y = 320, 620
    LABEL_X, LABEL_Y = 200, 620

    clicks = tk.IntVar(value=0)

    def on_click():
        clicks.set(clicks.get() + 1)
        label.config(text=f"Нажатий: {clicks.get()}")

    btn = RoundButton(root, size=50, text="+", command=on_click)
    btn.place(x=BTN_X, y=BTN_Y)

    label = tk.Label(root, text="Нажатий: 0", font=("Arial", 12), bg="#f0f0f0")
    label.place(x=LABEL_X, y=LABEL_Y)

    root.mainloop()


if __name__ == "__main__":
    main()