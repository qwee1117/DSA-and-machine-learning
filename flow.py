"""回归"""
import matplotlib.pyplot as plt
import numpy as np
import tkinter as tk
from sklearn.metrics import r2_score

root = tk.Tk()
root.geometry("900x600")
root.title("Regression")

x_ = tk.StringVar()
y_ = tk.StringVar()
x = []
y = []
success = tk.Label(root, text="添加成功", fg="green")


def add_(o):
    """1"""
    global x, y, success
    if o == 1:
        x += eval(f"[{x_.get()}]")
        y += eval(f"[{y_.get()}]")
    elif o == 0:
        try:
            xt = int(x_.get())
            yt = int(y_.get())
            x.append(xt)
            y.append(yt)
            x_.set("")
            y_.set("")
        except ValueError:
            xt = float(x_.get())
            yt = float(y_.get())
            x.append(xt)
            y.append(yt)
            x_.set("")
            y_.set("")
    try:
        success.destroy()
    except tk.TclError:
        pass
    success = tk.Label(root, text="添加成功", fg="green")
    success.place(x=425, y=170)


def clear_():
    """clear the list"""
    x.clear()
    y.clear()


def regression(x, y):
    """<UNK>"""
    model = np.poly1d(np.polyfit(x, y, 3))
    r = r2_score(y, model(x))
    print(r)
    plt.scatter(x, y)
    plt.plot(x, model(x))
    print("（", 100, "，", model(100), "）")
    plt.show()


x_ip = tk.Spinbox(root, from_=5, to=100, increment=0.1, textvariable=x_)
x_ip.pack()
y_ip = tk.Spinbox(root, from_=5, to=100, increment=0.1, textvariable=y_)
y_ip.pack()
start_button = tk.Button(root, text="Start")
start_button.bind("<Button-1>", lambda e: regression(x, y))
start_button.pack()
add_button = tk.Button(root, text="Add")
add_button.bind("<Button-1>", lambda e: add_(0))
add_button.pack()
add_button0 = tk.Button(root, text="Add(list)")
add_button0.bind("<Button-1>", lambda e: add_(1))
add_button0.pack()
clear_button = tk.Button(root, text="Clear")
clear_button.bind("<Button-1>", lambda e: clear_())
clear_button.pack()
root.mainloop()
