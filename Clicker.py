import tkinter as tk
import winsound

click_power = 1
upgrade_cost = 50
auto_clickers = 0
auto_cost = 1000
auto_power = 1
auto_upgrade_cost = 100
count_clicks = 0

def upgrade_auto():
    global count_clicks, auto_power, auto_upgrade_cost
    if count_clicks >= auto_upgrade_cost:
        count_clicks -= auto_upgrade_cost
        auto_power += 1
        auto_upgrade_cost *= 2
        label.config(text=f"Кліки: {count_clicks}")

clicker_window = tk.Tk()
clicker_window.title('Clicker')
clicker_window.geometry('500x500')
clicker_window.resizable(width=False, height=False)
clicker_window.configure(bg='cadetblue')

label = tk.Label(clicker_window, text=f"Кліки: {count_clicks}", bg="lightblue", font=("Arial", 25))
label.pack()

tk.Button(clicker_window, text="Upgrade Click", bg="lightblue", font=("Arial", 20), command=lambda: upgrade_click()).pack(side="bottom")
tk.Button(clicker_window, text="Buy Auto", bg="lightblue", font=("Arial", 20), command=lambda: buy_auto()).pack(side="left")
tk.Button(clicker_window, text="Upgrade Auto", bg="lightblue", font=("Arial", 17), command=lambda: upgrade_auto()).pack(side="right")

def click():
    global count_clicks
    count_clicks += click_power
    label.config(text=f"Кліки: {count_clicks}")
    try:
        winsound.PlaySound("click.wav", winsound.SND_ASYNC)
    except:
        pass

def upgrade_click():
    global count_clicks, click_power, upgrade_cost
    if count_clicks >= upgrade_cost:
        count_clicks -= upgrade_cost
        click_power += 1
        upgrade_cost *= 2
        label.config(text=f"Кліки: {count_clicks}")

def buy_auto():
    global count_clicks, auto_clickers, auto_cost
    if count_clicks >= auto_cost:
        count_clicks -= auto_cost
        auto_clickers += 1
        auto_cost *= 2
        label.config(text=f"Кліки: {count_clicks}")

def auto_click():
    global count_clicks
    count_clicks += auto_clickers * auto_power
    label.config(text=f"Кліки: {count_clicks}")
    clicker_window.after(1000, auto_click)

button = tk.Button(clicker_window, text="КЛІК!", bg="lightblue", font=("Arial", 20), command=click)
button.pack(expand=True)

auto_click()

clicker_window.mainloop()