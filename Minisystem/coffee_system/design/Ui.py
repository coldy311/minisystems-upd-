import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os


def build_ui(root, menu, add_to_cart, process_payment, remove_from_cart):

    root.geometry("1200x700")
    root.minsize(1000, 600)
    root.configure(bg="#1a0f0a")

    main = tk.Frame(root, bg="#1a0f0a")
    main.pack(fill="both", expand=True)

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    image_refs = []
    cart_img_refs = []
    current_category = tk.StringVar(value="ALL")

    LEFT_WIDTH = 180
    RIGHT_WIDTH = 240

    # ================= LEFT =================
    left = tk.Frame(main, bg="#2b1b12", width=LEFT_WIDTH)
    left.pack(side="left", fill="y")
    left.pack_propagate(False)

    tk.Label(left, text="☕ MARITES\nBREW",
             fg="white", bg="#2b1b12",
             font=("Arial", 20, "bold")).pack(pady=60)

    # ================= CENTER =================
    center = tk.Frame(main, bg="#1a0f0a")
    center.pack(side="left", fill="both", expand=True)

    canvas = tk.Canvas(center, bg="#1a0f0a", highlightthickness=0)
    scroll = tk.Frame(canvas, bg="#1a0f0a")

    scrollbar = tk.Scrollbar(center, command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    canvas.create_window((0, 0), window=scroll, anchor="nw")

    scroll.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    content = tk.Frame(scroll, bg="#1a0f0a")
    content.pack(fill="both", expand=True)

    tk.Label(content, text="DRINK MENU",
             fg="white", bg="#1a0f0a",
             font=("Arial", 26, "bold")).pack(pady=10)

    # ================= CATEGORY =================
    btn_frame = tk.Frame(content, bg="#1a0f0a")
    btn_frame.pack(pady=10)

    buttons = {}

    def set_cat(c):
        current_category.set(c)
        for k, b in buttons.items():
            b.config(bg="#1a0f0a", fg="white")
        buttons[c].config(bg="#d4af37", fg="black")
        render()

    def make_btn(text, cat):
        b = tk.Button(btn_frame, text=text,
                      command=lambda: set_cat(cat),
                      bg="#1a0f0a", fg="white",
                      font=("Arial", 11, "bold"),
                      width=10, bd=0)
        b.pack(side="left", padx=5)
        buttons[cat] = b

    make_btn("ALL", "ALL")
    make_btn("COFFEE", "Coffee")
    make_btn("FRUITY", "Fruity")
    make_btn("MILKTEA", "Milktea")

    buttons["ALL"].config(bg="#d4af37", fg="black")

    # ================= FIXED IMAGE SYSTEM =================
    def get_img(item):
        name = item[1].lower()

        images = {
            "americano": "Americano.webp",
            "cappuccino": "Cappuccino.jpg",
            "chocolate": "Chocolate.png",
            "milktea": "classictea.webp",
            "espresso": "Espresso.webp",
            "latte": "Latte.jpg",
            "mocha": "Mocha.jpg",
            "strawberry": "Strawberry.webp",
            "taro": "Taro.jpg",
            "wintermelon": "Wintermelon.png",
            "matcha": "Matcha.webp",
            "lemon": "Lemon.webp",
            "mango": "Mango.webp",
            "blueberry": "Blueberry.webp",
            "caramel": "Tigercaramel.jpg",
            "pineapple": "Pineapple.jpg"
        }


        if "milktea" in name or "classic" in name:
            path = os.path.join(BASE_DIR, "images", "classictea.webp")
            if os.path.exists(path):
                return path


        for k, v in images.items():
            if k in name:
                path = os.path.join(BASE_DIR, "images", v)
                if os.path.exists(path):
                    return path

        fallback = os.path.join(BASE_DIR, "images", "Espresso.webp", )
        return fallback if os.path.exists(fallback) else ""

    # ================= GRID =================
    def render():

        for w in content.winfo_children():
            if w != btn_frame:
                w.destroy()

        grid = tk.Frame(content, bg="#1a0f0a")
        grid.pack(fill="both", expand=True)

        cols = 4
        for i in range(cols):
            grid.grid_columnconfigure(i, weight=1)

        row = col = 0

        for item in menu:

            cat = item[3] if len(item) > 3 else "Coffee"

            if current_category.get() != "ALL" and cat != current_category.get():
                continue

            card = tk.Frame(grid, bg="#2a1a14", width=280, height=340)
            card.grid(row=row, column=col, padx=8, pady=8)
            card.grid_propagate(False)

            img_path = get_img(item)

            if img_path and os.path.exists(img_path):
                img = Image.open(img_path).resize((160, 160))
                photo = ImageTk.PhotoImage(img)
                tk.Label(card, image=photo, bg="#2a1a14").pack(pady=5)
                image_refs.append(photo)

            tk.Label(card, text=item[1], fg="white", bg="#2a1a14").pack()
            tk.Label(card, text=f"₱{item[2]}", fg="#d4af37", bg="#2a1a14").pack()

            qty = tk.IntVar(value=1)

            qf = tk.Frame(card, bg="#2a1a14")
            qf.pack()

            tk.Button(qf, text="-", command=lambda q=qty: q.set(max(1, q.get()-1))).pack(side="left")
            tk.Label(qf, textvariable=qty, width=2, bg="white").pack(side="left")
            tk.Button(qf, text="+", command=lambda q=qty: q.set(q.get()+1)).pack(side="left")

            tk.Button(card, text="ADD TO CART",
                      bg="#d4af37", fg="black",
                      command=lambda i=item, q=qty: add_to_cart(i, q.get())
                      ).pack(pady=8)

            col += 1
            if col >= cols:
                col = 0
                row += 1

    render()

    # ================= RIGHT CART =================
    right = tk.Frame(main, bg="#111", width=RIGHT_WIDTH)
    right.pack(side="right", fill="y")
    right.pack_propagate(False)

    tk.Label(right, text="CURRENT ORDER",
             fg="white", bg="#111",
             font=("Arial", 15, "bold")).pack(pady=10)

    cart_canvas = tk.Canvas(right, bg="#111", highlightthickness=0)
    cart_scrollbar = tk.Scrollbar(right, orient="vertical", command=cart_canvas.yview)

    cart_frame = tk.Frame(cart_canvas, bg="#111")

    cart_frame.bind("<Configure>", lambda e: cart_canvas.configure(
        scrollregion=cart_canvas.bbox("all")
    ))

    cart_canvas.create_window((0, 0), window=cart_frame, anchor="nw")
    cart_canvas.configure(yscrollcommand=cart_scrollbar.set)

    cart_canvas.pack(side="top", fill="both", expand=True)
    cart_scrollbar.pack(side="right", fill="y")

    box = tk.Frame(cart_frame, bg="#111")
    box.pack(fill="both", expand=True, padx=0, pady=10)

    widgets = []

    # ================= CART ITEM =================
    def add_cart_item_display(item, qty, total, idx):

        f = tk.Frame(box, bg="#222")
        f.pack(fill="x", pady=4)

        img_path = get_img(item)

        if img_path and os.path.exists(img_path):
            img = Image.open(img_path).resize((35, 35))
            photo = ImageTk.PhotoImage(img)
            tk.Label(f, image=photo, bg="#222").pack(side="left")
            cart_img_refs.append(photo)

        tk.Label(f, text=f"{item[1]} x{qty}",
                 fg="white", bg="#222").pack(side="left", padx=5)

        tk.Label(f, text=f"₱{total}",
                 fg="#d4af37", bg="#222").pack(side="left", padx=10)

        def remove():
            if f in widgets:
                i = widgets.index(f)
                remove_from_cart(i)
                f.destroy()
                widgets.remove(f)

        tk.Button(f, text="❌",
                  bg="red", fg="white",
                  width=2, command=remove).pack(side="right")

        widgets.append(f)

    def clear_cart_display():
        for w in widgets:
            w.destroy()
        widgets.clear()

    # ================= PAYMENT =================
    def pay():
        try:
            cash = float(cash_entry.get())
            total = float(total_label.cget("text").replace("TOTAL: ₱", ""))
            change = cash - total

            if change < 0:
                messagebox.showerror("Error", "Not enough cash")
                return

            change_label.config(text=f"Change: ₱{change:.2f}", fg="lime")

            popup = tk.Toplevel(root)
            popup.title("Success")
            popup.geometry("300x150")
            popup.configure(bg="#111")

            x = root.winfo_x() + 450
            y = root.winfo_y() + 250
            popup.geometry(f"300x150+{x}+{y}")

            tk.Label(popup, text="TRANSACTION SAVED",
                     fg="white", bg="#111",
                     font=("Arial", 12, "bold")).pack(pady=10)

            tk.Label(popup, text=f"CHANGE: ₱{change:.2f}",
                     fg="lime", bg="#111",
                     font=("Arial", 16, "bold")).pack()

            tk.Button(popup, text="OK", command=popup.destroy,
                      bg="green", fg="white").pack(pady=10)

            process_payment()

        except:
            messagebox.showerror("Error", "Invalid input")

    bottom = tk.Frame(right, bg="#111")
    bottom.pack(side="bottom", fill="x")

    subtotal_label = tk.Label(bottom, text="Subtotal: ₱0", fg="white", bg="#111")
    subtotal_label.pack(anchor="w")

    vat_label = tk.Label(bottom, text="VAT: ₱0", fg="white", bg="#111")
    vat_label.pack(anchor="w")

    total_label = tk.Label(bottom, text="TOTAL: ₱0",
                           fg="lime", bg="#111",
                           font=("Arial", 15, "bold"))
    total_label.pack(pady=5)

    cash_entry = tk.Entry(bottom)
    cash_entry.pack(fill="x", pady=5)

    change_label = tk.Label(bottom, text="Change: ₱0",
                            fg="lime", bg="#111")
    change_label.pack()

    tk.Button(bottom, text="PAY",
              bg="green", fg="white",
              command=pay).pack(pady=10)

    return (
        add_cart_item_display,
        clear_cart_display,
        cash_entry,
        subtotal_label,
        vat_label,
        total_label,
        change_label
    )