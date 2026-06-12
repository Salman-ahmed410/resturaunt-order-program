from tkinter import Label, Tk, ttk

from PIL import Image, ImageTk

root = Tk()
root.title("MCdonelds self-order screen")
root.geometry("1920x1080")

quantity = {
    "cb": 0,
    "bm": 0,
    "ff": 0,
    "cc": 0,
}


def calculate_total():
    return (
        quantity["cb"] * 1.99
        + quantity["bm"] * 4.99
        + quantity["ff"] * 0.99
        + quantity["cc"] * 0.99
    )


def update_menu_counts():
    labelquantity1.config(text=str(quantity["cb"]))
    labelquantity2.config(text=str(quantity["bm"]))
    labelquantity3.config(text=str(quantity["ff"]))
    labelquantity4.config(text=str(quantity["cc"]))


def update_summary():
    labelCB_summary.config(text=f"Chicken Burger: {quantity['cb']}")
    labelBM_summary.config(text=f"BIG MEC: {quantity['bm']}")
    labelFF_summary.config(text=f"French Fries: {quantity['ff']}")
    labelCC_summary.config(text=f"Coca Cola: {quantity['cc']}")
    labeltotal.config(text=f"Total Price: ${calculate_total():.2f}")


def add_background(frame):
    root.update_idletasks()
    image = Image.open("background.jpg").convert("RGBA")
    image = image.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(image)

    background = Label(frame, image=photo, borderwidth=0)
    background.image = photo
    background.place(x=0, y=0, relwidth=1, relheight=1)
    background.lower()


def show_screen(frame):
    frame.tkraise()
    if frame is summary_frame:
        update_summary()


def add_item(key):
    quantity[key] += 1
    update_menu_counts()


def remove_item(key):
    if quantity[key] > 0:
        quantity[key] -= 1
        update_menu_counts()


welcome_frame = ttk.Frame(root)
menu_frame = ttk.Frame(root)
summary_frame = ttk.Frame(root)

for frame in (welcome_frame, menu_frame, summary_frame):
    frame.grid(row=0, column=0, sticky="nsew")
    add_background(frame)

label_welcome = ttk.Label(
    welcome_frame,
    text="Welcome to MCdonelds self-order screen",
    font=("Arial", 24),
)
label_welcome.pack(pady=30)

button_dine = ttk.Button(
    welcome_frame,
    text="Dine In",
    command=lambda: show_screen(menu_frame),
)
button_dine.pack(pady=10)

button_take = ttk.Button(
    welcome_frame,
    text="Take Out",
    command=lambda: show_screen(menu_frame),
)
button_take.pack(pady=10)

label_menu = ttk.Label(menu_frame, text="Menu", font=("Arial", 18))
label_menu.grid(row=0, column=0, columnspan=5, pady=20)

labelCB = ttk.Label(menu_frame, text="Chicken Burger ($1.99 per burger)")
labelCB.grid(row=1, column=0, sticky="w", padx=10, pady=10)
buttonCB = ttk.Button(menu_frame, text="Add to Order", command=lambda: add_item("cb"))
buttonCB.grid(row=1, column=1, padx=10, pady=10)
button_remove_cb = ttk.Button(menu_frame, text="Remove from Order", command=lambda: remove_item("cb"))
button_remove_cb.grid(row=1, column=2, padx=10, pady=10)
labelquantity1 = ttk.Label(menu_frame, text="0", background="lightgrey")
labelquantity1.grid(row=1, column=3, padx=10, pady=10)

labelBM = ttk.Label(menu_frame, text="BIG MEC ($4.99 per burger)")
labelBM.grid(row=2, column=0, sticky="w", padx=10, pady=10)
buttonBM = ttk.Button(menu_frame, text="Add to Order", command=lambda: add_item("bm"))
buttonBM.grid(row=2, column=1, padx=10, pady=10)
button_remove_bm = ttk.Button(menu_frame, text="Remove from Order", command=lambda: remove_item("bm"))
button_remove_bm.grid(row=2, column=2, padx=10, pady=10)
labelquantity2 = ttk.Label(menu_frame, text="0", background="lightgrey")
labelquantity2.grid(row=2, column=3, padx=10, pady=10)

labelFF = ttk.Label(menu_frame, text="French Fries ($0.99 per basket)")
labelFF.grid(row=3, column=0, sticky="w", padx=10, pady=10)
buttonFF = ttk.Button(menu_frame, text="Add to Order", command=lambda: add_item("ff"))
buttonFF.grid(row=3, column=1, padx=10, pady=10)
button_remove_ff = ttk.Button(menu_frame, text="Remove from Order", command=lambda: remove_item("ff"))
button_remove_ff.grid(row=3, column=2, padx=10, pady=10)
labelquantity3 = ttk.Label(menu_frame, text="0", background="lightgrey")
labelquantity3.grid(row=3, column=3, padx=10, pady=10)

labelCC = ttk.Label(menu_frame, text="Coca Cola ($0.99 per can)")
labelCC.grid(row=4, column=0, sticky="w", padx=10, pady=10)
buttonCC = ttk.Button(menu_frame, text="Add to Order", command=lambda: add_item("cc"))
buttonCC.grid(row=4, column=1, padx=10, pady=10)
button_remove_cc = ttk.Button(menu_frame, text="Remove from Order", command=lambda: remove_item("cc"))
button_remove_cc.grid(row=4, column=2, padx=10, pady=10)
labelquantity4 = ttk.Label(menu_frame, text="0", background="lightgrey")
labelquantity4.grid(row=4, column=3, padx=10, pady=10)

button_summary = ttk.Button(menu_frame, text="View Summary", command=lambda: show_screen(summary_frame))
button_summary.grid(row=5, column=0, columnspan=4, pady=20)

labelsummary = ttk.Label(summary_frame, text="Order Summary", font=("Arial", 18))
labelsummary.grid(row=0, column=0, columnspan=2, pady=10)

labelCB_summary = ttk.Label(summary_frame, text="")
labelCB_summary.grid(row=1, column=0, sticky="w", padx=10, pady=5)
labelBM_summary = ttk.Label(summary_frame, text="")
labelBM_summary.grid(row=2, column=0, sticky="w", padx=10, pady=5)
labelFF_summary = ttk.Label(summary_frame, text="")
labelFF_summary.grid(row=3, column=0, sticky="w", padx=10, pady=5)
labelCC_summary = ttk.Label(summary_frame, text="")
labelCC_summary.grid(row=4, column=0, sticky="w", padx=10, pady=5)
labeltotal = ttk.Label(summary_frame, text="")
labeltotal.grid(row=5, column=0, sticky="w", padx=10, pady=10)

button_back = ttk.Button(summary_frame, text="Back to Menu", command=lambda: show_screen(menu_frame))
button_back.grid(row=6, column=0, padx=10, pady=20)

show_screen(welcome_frame)
root.mainloop()



    