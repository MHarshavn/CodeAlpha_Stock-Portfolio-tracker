import tkinter as tk
from tkinter import ttk, messagebox


# ==============================
# Main Window
# ==============================

root = tk.Tk()
root.title("Stock Portfolio Tracker")
root.geometry("850x780")
root.resizable(False, False)
root.configure(bg="#f4f6f8")


# ==============================
# Colors
# ==============================

BG_COLOR = "#f4f6f8"
CARD_COLOR = "#ffffff"
PRIMARY_COLOR = "#2563eb"
DANGER_COLOR = "#dc2626"
SUCCESS_COLOR = "#16a34a"
TEXT_COLOR = "#1f2937"
SECONDARY_TEXT = "#6b7280"


# ==============================
# Variables
# ==============================

total_investment = 0.0


# ==============================
# Functions
# ==============================

def update_total():
    """Update the total investment displayed on screen."""
    total_label.config(
        text=f"₹{total_investment:,.2f}"
    )


def add_stock():
    """Add a stock to the portfolio table."""
    global total_investment

    stock_name = stock_name_entry.get().strip()
    quantity = quantity_entry.get().strip()
    price = price_entry.get().strip()

    # Validate stock name
    if not stock_name:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a stock name."
        )
        return

    # Validate quantity
    try:
        quantity = int(quantity)

        if quantity <= 0:
            messagebox.showerror(
                "Invalid Input",
                "Quantity must be greater than 0."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Quantity must be a whole number."
        )
        return

    # Validate price
    try:
        price = float(price)

        if price <= 0:
            messagebox.showerror(
                "Invalid Input",
                "Stock price must be greater than 0."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Stock price must be a valid number."
        )
        return

    # Calculate investment
    investment = quantity * price

    # Add stock to table
    portfolio_table.insert(
        "",
        tk.END,
        values=(
            stock_name.upper(),
            quantity,
            f"₹{price:,.2f}",
            f"₹{investment:,.2f}"
        )
    )

    # Update total investment
    total_investment += investment
    update_total()

    # Clear input fields
    stock_name_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)

    # Return cursor to stock name
    stock_name_entry.focus()


def delete_stock():
    """Delete the selected stock from the portfolio."""
    global total_investment

    selected_item = portfolio_table.selection()

    if not selected_item:
        messagebox.showwarning(
            "No Selection",
            "Please select a stock to delete."
        )
        return

    # Get selected row
    item = portfolio_table.item(selected_item[0])
    values = item["values"]

    # Get investment value
    investment = float(
        str(values[3])
        .replace("₹", "")
        .replace(",", "")
    )

    # Subtract investment
    total_investment -= investment

    # Delete selected row
    portfolio_table.delete(selected_item[0])

    # Update total
    update_total()


def clear_portfolio():
    """Clear all stocks from the portfolio."""
    global total_investment

    # Check if portfolio is already empty
    if not portfolio_table.get_children():
        messagebox.showinfo(
            "Portfolio Empty",
            "There are no stocks in the portfolio."
        )
        return

    # Confirmation
    confirmation = messagebox.askyesno(
        "Clear Portfolio",
        "Are you sure you want to clear the entire portfolio?"
    )

    if confirmation:

        # Delete all rows
        for item in portfolio_table.get_children():
            portfolio_table.delete(item)

        # Reset total
        total_investment = 0.0

        # Update display
        update_total()


# ==============================
# Header
# ==============================

header_frame = tk.Frame(
    root,
    bg=PRIMARY_COLOR,
    height=110
)

header_frame.pack(
    fill="x"
)

header_frame.pack_propagate(False)


title_label = tk.Label(
    header_frame,
    text="📈 Stock Portfolio Tracker",
    font=("Arial", 26, "bold"),
    bg=PRIMARY_COLOR,
    fg="white"
)

title_label.pack(
    pady=(20, 2)
)


subtitle_label = tk.Label(
    header_frame,
    text="Manage your stock investments easily",
    font=("Arial", 11),
    bg=PRIMARY_COLOR,
    fg="white"
)

subtitle_label.pack()


# ==============================
# Main Content
# ==============================

main_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=25
)


# ==============================
# Add Stock Card
# ==============================

input_card = tk.Frame(
    main_frame,
    bg=CARD_COLOR,
    bd=1,
    relief="solid"
)

input_card.pack(
    fill="x",
    pady=(0, 20)
)


input_title = tk.Label(
    input_card,
    text="Add Stock",
    font=("Arial", 16, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

input_title.grid(
    row=0,
    column=0,
    columnspan=4,
    sticky="w",
    padx=20,
    pady=(15, 10)
)


# Stock Name
tk.Label(
    input_card,
    text="Stock Name",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
).grid(
    row=1,
    column=0,
    padx=20,
    pady=(5, 5),
    sticky="w"
)


stock_name_entry = tk.Entry(
    input_card,
    font=("Arial", 12),
    width=20,
    bd=1,
    relief="solid"
)

stock_name_entry.grid(
    row=2,
    column=0,
    padx=20,
    pady=(0, 20)
)


# Quantity
tk.Label(
    input_card,
    text="Quantity",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
).grid(
    row=1,
    column=1,
    padx=10,
    pady=(5, 5),
    sticky="w"
)


quantity_entry = tk.Entry(
    input_card,
    font=("Arial", 12),
    width=15,
    bd=1,
    relief="solid"
)

quantity_entry.grid(
    row=2,
    column=1,
    padx=10,
    pady=(0, 20)
)


# Stock Price
tk.Label(
    input_card,
    text="Stock Price (₹)",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
).grid(
    row=1,
    column=2,
    padx=10,
    pady=(5, 5),
    sticky="w"
)


price_entry = tk.Entry(
    input_card,
    font=("Arial", 12),
    width=15,
    bd=1,
    relief="solid"
)

price_entry.grid(
    row=2,
    column=2,
    padx=10,
    pady=(0, 20)
)


# Add Stock Button
add_button = tk.Button(
    input_card,
    text="＋ Add Stock",
    font=("Arial", 11, "bold"),
    bg=PRIMARY_COLOR,
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    bd=0,
    padx=15,
    pady=8,
    cursor="hand2",
    command=add_stock
)

add_button.grid(
    row=2,
    column=3,
    padx=20,
    pady=(0, 20)
)


# ==============================
# Portfolio Card
# ==============================

table_card = tk.Frame(
    main_frame,
    bg=CARD_COLOR,
    bd=1,
    relief="solid"
)

table_card.pack(
    fill="both",
    expand=True
)


table_title = tk.Label(
    table_card,
    text="My Portfolio",
    font=("Arial", 16, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

table_title.pack(
    anchor="w",
    padx=20,
    pady=(15, 10)
)


# ==============================
# Table Style
# ==============================

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="white",
    foreground=TEXT_COLOR,
    rowheight=35,
    fieldbackground="white",
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background="#e5e7eb",
    foreground=TEXT_COLOR,
    font=("Arial", 10, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[
        ("selected", "#dbeafe")
    ],
    foreground=[
        ("selected", TEXT_COLOR)
    ]
)


# ==============================
# Portfolio Table
# ==============================

columns = (
    "Stock",
    "Quantity",
    "Price",
    "Total Investment"
)


portfolio_table = ttk.Treeview(
    table_card,
    columns=columns,
    show="headings",
    height=7
)


portfolio_table.heading(
    "Stock",
    text="Stock"
)

portfolio_table.heading(
    "Quantity",
    text="Quantity"
)

portfolio_table.heading(
    "Price",
    text="Price"
)

portfolio_table.heading(
    "Total Investment",
    text="Total Investment"
)


portfolio_table.column(
    "Stock",
    width=150,
    anchor="center"
)

portfolio_table.column(
    "Quantity",
    width=120,
    anchor="center"
)

portfolio_table.column(
    "Price",
    width=150,
    anchor="center"
)

portfolio_table.column(
    "Total Investment",
    width=180,
    anchor="center"
)


portfolio_table.pack(
    padx=20,
    pady=5
)


# ==============================
# Action Buttons
# ==============================

button_frame = tk.Frame(
    table_card,
    bg=CARD_COLOR
)

button_frame.pack(
    pady=12
)


# Delete Selected Button
delete_button = tk.Button(
    button_frame,
    text="Delete Selected",
    font=("Arial", 10, "bold"),
    bg=DANGER_COLOR,
    fg="white",
    activebackground="#b91c1c",
    activeforeground="white",
    bd=0,
    padx=20,
    pady=10,
    cursor="hand2",
    command=delete_stock
)

delete_button.grid(
    row=0,
    column=0,
    padx=8
)


# Clear Portfolio Button
clear_button = tk.Button(
    button_frame,
    text="Clear Portfolio",
    font=("Arial", 10, "bold"),
    bg="#6b7280",
    fg="white",
    activebackground="#4b5563",
    activeforeground="white",
    bd=0,
    padx=20,
    pady=10,
    cursor="hand2",
    command=clear_portfolio
)

clear_button.grid(
    row=0,
    column=1,
    padx=8
)


# ==============================
# Total Investment Card
# ==============================

total_card = tk.Frame(
    main_frame,
    bg="#ecfdf5",
    bd=1,
    relief="solid"
)

total_card.pack(
    fill="x",
    pady=(20, 0)
)


total_title = tk.Label(
    total_card,
    text="Total Portfolio Investment",
    font=("Arial", 11),
    bg="#ecfdf5",
    fg=SECONDARY_TEXT
)

total_title.pack(
    pady=(12, 0)
)


total_label = tk.Label(
    total_card,
    text="₹0.00",
    font=("Arial", 24, "bold"),
    bg="#ecfdf5",
    fg=SUCCESS_COLOR
)

total_label.pack(
    pady=(2, 12)
)


# ==============================
# Keyboard Support
# ==============================

root.bind(
    "<Return>",
    lambda event: add_stock()
)


# ==============================
# Start Application
# ==============================

stock_name_entry.focus()

root.mainloop()