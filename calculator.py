import tkinter as tk


class CalcButton(tk.Button):
    def __init__(self, parent, text, command=None, font_size=26):
        bg_color = "#333333"
        fg_color = "white"

        if text in ["AC", "+/-", "%"]:
            bg_color = "#a5a5a5"
            fg_color = "black"
        elif text in ["/", "*", "-", "+", "="]:
            bg_color = "#ff9500"

        super().__init__(
            parent,
            text=text,
            font=("Arial", font_size),
            bg=bg_color,
            fg=fg_color,
            bd=0,
            padx=8,
            pady=8,
            relief="flat",
            activebackground=bg_color,
            activeforeground=fg_color,
            command=command,
        )


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        # Fixed calculator window size
        self.calc_width = 350
        self.calc_height = 550

        # center the window on the screen with fixed size
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = (screen_w - self.calc_width) // 2
        y = (screen_h - self.calc_height) // 2
        self.root.geometry(f"{self.calc_width}x{self.calc_height}+{x}+{y}")
        self.root.configure(bg="black")
        self.root.resizable(False, False)

        self.expression = ""

        self.display_var = tk.StringVar()

        # Create a frame that fills the root exactly so there are no outer margins
        self.calc_frame = tk.Frame(self.root, width=self.calc_width, height=self.calc_height, bg="black")
        # disable geometry propagation so the frame keeps exact height/width
        self.calc_frame.pack_propagate(False)
        self.calc_frame.pack(fill="both", expand=False)

        self.create_display()
        self.create_buttons()

    def create_display(self):
        # display uses a variable font size to avoid overflow
        self.display_font_size = 28
        display = tk.Entry(
            self.calc_frame,
            textvariable=self.display_var,
            bd=0,
            bg="black",
            fg="white",
            justify="right",
            insertbackground="white"
        )
        display.pack(fill="x", ipadx=8, ipady=18, padx=6, pady=(6, 0))

    def create_buttons(self):
        # Button grid sits inside the calc_frame. Make it fill remaining space
        button_frame = tk.Frame(self.calc_frame, bg="black")
        button_frame.pack(fill="both", expand=True, padx=4, pady=(0,4))

        buttons = [
            ["AC", "+/-", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="]
        ]

        for r, row in enumerate(buttons):
            for c, button in enumerate(row):
                col = c
                colspan = 1

                # Last row has 3 items: ["0", ".", "="]
                # Layout desired: 0 spans columns 0-1, . at column 2, = at column 3
                if len(row) == 3:
                    if button == "0":
                        col = 0
                        colspan = 2
                    elif button == ".":
                        col = 2
                    elif button == "=":
                        col = 3
                else:
                    if button == "0":
                        colspan = 2

                btn = self.create_button(button_frame, button)
                btn.grid(row=r, column=col, columnspan=colspan, sticky="nsew")

        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1, uniform="row")
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1, uniform="col")

    def create_button(self, parent, text):
        return CalcButton(parent, text, command=lambda: self.on_button_click(text), font_size=26)

    def on_button_click(self, char):
        if char == "AC":
            self.expression = ""
            self.display_var.set("")

        elif char == "=":
            try:
                result = str(eval(self.expression))
                self._set_display_text(result)
                self.expression = result
            except:
                self._set_display_text("Error", temporary=True)
                self.expression = ""

        elif char == "+/-":
            try:
                if self.expression:
                    self.expression = str(-1 * float(self.expression))
                    self.display_var.set(self.expression)
            except:
                pass

        elif char == "%":
            try:
                self.expression = str(float(self.expression) / 100)
                self._set_display_text(self.expression)
            except:
                pass

        else:
            self.expression += str(char)
            self._set_display_text(self.expression)

    def _set_display_text(self, text, temporary: bool = False):
        # adjust display font size for long text
        display_len = len(text)
        if display_len > 12:
            size = max(12, int(self.display_font_size - (display_len - 12)))
        else:
            size = self.display_font_size

        # find the Entry widget and update its font and text
        for child in self.calc_frame.winfo_children():
            if isinstance(child, tk.Entry):
                child.config(font=("Arial", size))
                break

        self.display_var.set(text)

        if temporary:
            # clear after 1.5 seconds
            self.root.after(1500, lambda: self.display_var.set(""))


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
