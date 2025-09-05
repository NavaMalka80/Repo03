# ui.py
import tkinter as tk
from logic import CalculatorLogic

class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("מחשבון ניאון 🚀")
        self.root.geometry("520x700")
        self.root.config(bg="#0d0d0d")  # רקע שחור לחלוטין

        self.logic = CalculatorLogic()

        # תצוגה - כמו מסך ניאון
        self.display = tk.Entry(
            root,
            font=("Consolas", 32, "bold"),
            bg="#0d0d0d", fg="#39ff14",  # ירוק ניאון
            insertbackground="#39ff14", # גם הסמן זוהר
            border=0, justify="right"
        )
        self.display.pack(expand=True, fill="both", ipady=30, padx=15, pady=15)

        # מסגרת כפתורים
        self.buttons_frame = tk.Frame(root, bg="#0d0d0d")
        self.buttons_frame.pack(expand=True, fill="both", padx=10, pady=10)

        self.create_buttons()

    def create_buttons(self):
        buttons = [
            ["7", "8", "9", "/", "sin"],
            ["4", "5", "6", "*", "cos"],
            ["1", "2", "3", "-", "tan"],
            ["0", "C", "=", "+", "^"],
            ["√", "π", "log", "(", ")"]
        ]

        neon_colors = {
            "numbers": "#00fff7",
            "ops": "#ff2e63",
            "func": "#08d9d6",
            "eq": "#f9ed69",
            "clear": "#ff1744"
        }

        for row_index, row in enumerate(buttons):
            for col_index, text in enumerate(row):
                # בחירת צבע לפי סוג הכפתור
                if text.isdigit():
                    color = neon_colors["numbers"]
                elif text in ["+", "-", "*", "/", "^", "√"]:
                    color = neon_colors["ops"]
                elif text in ["C"]:
                    color = neon_colors["clear"]
                elif text in ["="]:
                    color = neon_colors["eq"]
                else:
                    color = neon_colors["func"]

                button = tk.Button(
                    self.buttons_frame,
                    text=text,
                    font=("Consolas", 18, "bold"),
                    bg="#1a1a1a",
                    fg=color,
                    activeforeground="black",
                    border=0,
                    relief="flat",
                    highlightthickness=2,
                    highlightbackground=color,  # קו מסגרת ניאון
                    command=lambda t=text, b=None: self.on_button_click(t, b)
                )
                button.grid(row=row_index, column=col_index, sticky="nsew", padx=8, pady=8, ipadx=10, ipady=10)

                # עדכון command עם הכפתור עצמו
                button.config(command=lambda t=text, b=button: self.on_button_click(t, b))

                # אפקט hover
                button.bind("<Enter>", lambda e, b=button, c=color: b.config(bg=c, fg="black"))
                button.bind("<Leave>", lambda e, b=button: b.config(bg="#1a1a1a", fg=color))

        # התאמת גדלים
        for i in range(5):
            self.buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(5):
            self.buttons_frame.grid_columnconfigure(j, weight=1)

    def animate_button(self, button, color_from, color_to, steps=10, step=0):
        if step <= steps:
            r1, g1, b1 = self.root.winfo_rgb(color_from)
            r2, g2, b2 = self.root.winfo_rgb(color_to)
            r = int(r1 + (r2 - r1) * step / steps)
            g = int(g1 + (g2 - g1) * step / steps)
            b = int(b1 + (b2 - b1) * step / steps)
            hex_color = f"#{r//256:02x}{g//256:02x}{b//256:02x}"
            button.config(bg=hex_color)
            self.root.after(15, lambda: self.animate_button(button, color_from, color_to, steps, step + 1))

    def on_button_click(self, char, button):
        if button:
            original_color = button.cget("fg")  # לוקחים את צבע הניאון
            self.animate_button(button, "#ffffff", "#1a1a1a")  # אנימציית קליק

        if char == "C":
            self.display.delete(0, tk.END)
            self.logic.clear()
        elif char == "=":
            result = self.logic.calculate()
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, result)
        else:
            expr = self.logic.add_to_expression(char if char not in ["sin", "cos", "tan", "log"] else f"math.{char}(")
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, expr)
