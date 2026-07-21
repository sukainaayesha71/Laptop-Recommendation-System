import tkinter as tk
from tkinter import ttk, messagebox
from connector import get_recommendations, get_explanation

# ── Professional Color Theme ───────────────────────────────
BG          = "#0F172A"
PANEL       = "#111C33"
ENTRY_BG    = "#1E293B"
ACCENT      = "#38BDF8"
ACCENT_HOV  = "#0EA5E9"
BORDER      = "#334155"
TEXT_DARK   = "#E2E8F0"
TEXT_MID    = "#94A3B8"
RESULT_BG   = "#0B1220"

# ── Root Window ───────────────────────────────
root = tk.Tk()
root.title("Laptop Recommendation Expert System")
root.state("zoomed")
root.configure(bg=BG)

# ── Style ───────────────────────────────
style = ttk.Style()
style.theme_use("clam")

style.configure("Modern.TCombobox",
    fieldbackground=ENTRY_BG,
    background=ENTRY_BG,
    foreground=TEXT_DARK,
    bordercolor=BORDER,
    arrowcolor=ACCENT,
    padding=6,
    font=("Segoe UI", 10)
)

# ── Card helper ───────────────────────────────
def card(parent, **kwargs):
    return tk.Frame(
        parent,
        bg=PANEL,
        highlightbackground=BORDER,
        highlightthickness=1,
        **kwargs
    )

# ═════════════════ HEADER ═════════════════
header = tk.Frame(root, bg=PANEL, pady=20)
header.pack(fill="x")

tk.Label(
    header,
    text="Laptop Recommendation Expert System",
    font=("Segoe UI", 18, "bold"),
    bg=PANEL,
    fg=ACCENT
).pack()

tk.Label(
    header,
    text="AI Powered System | Prolog + Python | CSC462",
    font=("Segoe UI", 10),
    bg=PANEL,
    fg=TEXT_MID
).pack()

# ═════════════════ INPUT ═════════════════
input_frame = tk.Frame(root, bg=BG)
input_frame.pack(fill="x", padx=40, pady=20)

panel = card(input_frame, padx=25, pady=20)
panel.pack(fill="x")

tk.Label(panel, text="User Preferences",
         font=("Segoe UI", 12, "bold"),
         bg=PANEL, fg=TEXT_DARK).grid(row=0, column=0, columnspan=4, sticky="w", pady=10)

# Purpose
tk.Label(panel, text="Purpose", bg=PANEL, fg=TEXT_MID,
         font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w")

purpose_var = tk.StringVar(value="student")

purpose_menu = ttk.Combobox(
    panel,
    textvariable=purpose_var,
    state="readonly",
    values=["student", "gaming", "professional", "business"],
    style="Modern.TCombobox",
    width=20
)
purpose_menu.grid(row=1, column=1, padx=10)

# Budget
tk.Label(panel, text="Budget (PKR)", bg=PANEL, fg=TEXT_MID,
         font=("Segoe UI", 10)).grid(row=1, column=2, sticky="w")

budget_var = tk.StringVar(value="150000")

budget_entry = tk.Entry(
    panel,
    textvariable=budget_var,
    bg=ENTRY_BG,
    fg=TEXT_DARK,
    insertbackground=ACCENT,
    relief="flat",
    font=("Segoe UI", 10),
    width=20
)
budget_entry.grid(row=1, column=3, padx=10)

# ═════════════════ RESULTS AREA (FIXED) ═════════════════
result_frame = tk.Frame(root, bg=BG)
result_frame.pack(fill="both", expand=True, padx=40, pady=20)

box_frame = card(result_frame)
box_frame.pack(fill="both", expand=True)

canvas = tk.Canvas(box_frame, bg=RESULT_BG, highlightthickness=0)
scrollbar = ttk.Scrollbar(box_frame, orient="vertical", command=canvas.yview)

scrollable_frame = tk.Frame(canvas, bg=RESULT_BG)

# window inside canvas
scrollable_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ── FIX 1: scroll region update ──
def on_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

scrollable_frame.bind("<Configure>", on_frame_configure)

# ── FIX 2: full width cards ──
def on_canvas_configure(event):
    canvas.itemconfig(scrollable_window, width=event.width)

canvas.bind("<Configure>", on_canvas_configure)

# ── FIX 3: mouse wheel scroll ──
def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

# ═════════════════ SEARCH FUNCTION ═════════════════
def search():
    try:
        budget = int(budget_var.get())
    except:
        messagebox.showerror("Error", "Enter valid budget")
        return

    purpose = purpose_var.get()

    # clear old results
    for widget in scrollable_frame.winfo_children():
        widget.destroy()

    data = get_recommendations(purpose, budget)

    if not data:
        tk.Label(
            scrollable_frame,
            text="No results found",
            bg=RESULT_BG,
            fg=TEXT_MID,
            font=("Segoe UI", 12)
        ).pack(pady=20)
        return

    for i, laptop in enumerate(data, 1):

        card_frame = tk.Frame(
            scrollable_frame,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1,
            padx=15,
            pady=12
        )
        card_frame.pack(fill="x", pady=10)

        # BIG Laptop Name
        tk.Label(
            card_frame,
            text=f"{i}. {laptop}",
            bg=PANEL,
            fg=ACCENT,
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w")

        explanation = get_explanation(laptop)

        tk.Label(
            card_frame,
            text=explanation,
            bg=PANEL,
            fg=TEXT_MID,
            font=("Segoe UI", 10),
            wraplength=900,
            justify="left"
        ).pack(anchor="w", pady=5)

# ═════════════════ BUTTON ═════════════════
btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack()

tk.Button(
    btn_frame,
    text="Search Laptops",
    command=search,
    bg=ACCENT,
    fg="white",
    font=("Segoe UI", 11, "bold"),
    activebackground=ACCENT_HOV,
    relief="flat",
    padx=20,
    pady=10
).pack(pady=10)

# ═════════════════ RUN ═════════════════
root.mainloop()