import tkinter as tk
from tkinter import messagebox, filedialog
from db_mysql import get_menu, save_transaction, save_transaction1, connect_db
from design.Ui import build_ui
import random

menu = get_menu()
cart = []

# =========================
# UI REFS
# =========================
add_cart_item_display = None
clear_cart_display = None
cash_entry = None
subtotal_label = None
vat_label = None
total_label = None
change_label = None


# =========================
# TOTAL UPDATE
# =========================
def update_total():
    if subtotal_label is None:
        return 0

    subtotal = sum(i["total"] for i in cart)
    vat = subtotal * 0.12
    total = subtotal + vat

    subtotal_label.config(text=f"Subtotal: ₱{subtotal:.2f}")
    vat_label.config(text=f"VAT (12%): ₱{vat:.2f}")
    total_label.config(text=f"TOTAL: ₱{total:.2f}")

    return total


# =========================
# REFRESH MENU
# =========================
def refresh_menu():
    global menu
    menu = get_menu()


# =========================
# ADD PRODUCT (POPUP)
# =========================
def open_add_product():
    win = tk.Toplevel(root)
    win.title("Add Product")
    win.geometry("350x350")
    win.configure(bg="#1a0f0a")

    tk.Label(win, text="ADD PRODUCT", fg="white", bg="#1a0f0a",
             font=("Arial", 14, "bold")).pack(pady=10)

    name = tk.Entry(win)
    name.pack(pady=5)
    name.insert(0, "Product Name")

    price = tk.Entry(win)
    price.pack(pady=5)
    price.insert(0, "Price")

    category = tk.Entry(win)
    category.pack(pady=5)
    category.insert(0, "Category")

    image_path = {"path": ""}

    def choose_image():
        file = filedialog.askopenfilename(
            filetypes=[("Image", "*.png *.jpg *.jpeg *.webp")]
        )
        image_path["path"] = file

    tk.Button(win, text="Choose Image", command=choose_image).pack(pady=10)

    def save():
        try:
            conn = connect_db()
            cur = conn.cursor()

            cur.execute("""
                INSERT INTO menu (name, price, category, image)
                VALUES (%s, %s, %s, %s)
            """, (
                name.get(),
                float(price.get()),
                category.get(),
                image_path["path"]
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Product Added!")

            refresh_menu()
            rebuild_ui()
            win.destroy()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(win, text="SAVE", bg="green", fg="white",
              command=save).pack(pady=15)


# =========================
# ADD TO CART
# =========================
def add_to_cart(item, qty):
    try:
        qty = max(1, int(qty))
        total = item[2] * qty

        cart.append({
            "name": item[1],
            "category": item[3],
            "price": item[2],
            "qty": qty,
            "total": total
        })

        if add_cart_item_display:
            add_cart_item_display(item, qty, total, len(cart)-1)

        update_total()

    except:
        messagebox.showerror("Error", "Invalid quantity")


# =========================
# REMOVE ITEM
# =========================
def remove_from_cart(i):
    if 0 <= i < len(cart):
        cart.pop(i)
        update_total()


# =========================
# PAYMENT
# =========================
def process_payment():
    try:
        total = update_total()
        cash = float(cash_entry.get())

        if cash < total:
            messagebox.showerror("Error", "Insufficient cash")
            return

        change = cash - total
        change_label.config(text=f"Change: ₱{change:.2f}")

        tx = "TX-" + str(random.randint(1000, 9999))

        save_transaction1(
            tx,
            ", ".join([f"{i['name']} x{i['qty']}" for i in cart]),
            total,
            cash,
            change
        )

        for i in cart:
            save_transaction(
                i["name"], i["category"], i["price"],
                i["qty"], i["total"], cash, change
            )

        cart.clear()
        clear_cart_display()

        subtotal_label.config(text="Subtotal: ₱0.00")
        vat_label.config(text="VAT: ₱0.00")
        total_label.config(text="TOTAL: ₱0.00")
        change_label.config(text="Change: ₱0.00")
        cash_entry.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Invalid input")


# =========================
# REBUILD UI
# =========================
def rebuild_ui():
    global add_cart_item_display, clear_cart_display
    global cash_entry, subtotal_label, vat_label, total_label, change_label

    for w in root.winfo_children():
        w.destroy()

    build_top_bar()

    (
        add_cart_item_display,
        clear_cart_display,
        cash_entry,
        subtotal_label,
        vat_label,
        total_label,
        change_label
    ) = build_ui(
        root,
        menu,
        add_to_cart,
        process_payment,
        remove_from_cart
    )


# =========================
# TOP BAR (ADD PRODUCT BUTTON)
# =========================
def build_top_bar():
    top = tk.Frame(root, bg="#1a0f0a", height=40)
    top.pack(fill="x")

    tk.Button(
        top,
        text="➕ Add Product",
        bg="orange",
        fg="black",
        command=open_add_product
    ).pack(side="right", padx=10, pady=5)


# =========================
# MAIN
# =========================
root = tk.Tk()
root.title("Coffee POS")
root.geometry("1400x800")
root.minsize(1000, 600)

build_top_bar()

(
    add_cart_item_display,
    clear_cart_display,
    cash_entry,
    subtotal_label,
    vat_label,
    total_label,
    change_label
) = build_ui(
    root,
    menu,
    add_to_cart,
    process_payment,
    remove_from_cart
)

root.mainloop()