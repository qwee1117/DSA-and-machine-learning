"""0"""
import matplotlib.pyplot as plt
import scipy.stats as stats
import tkinter as tk

root = tk.Tk()
root.geometry("900x600")
root.title("Linear Regression")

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


def linregress(x, y):
    """1"""
    slope, intercept, r, p, std_err = stats.linregress(x, y)

    def myfunc(_x):
        """n"""
        return slope * _x + intercept

    my_model = list(map(myfunc, x))
    print(slope, intercept, r, p, std_err)
    plt.scatter(x, y)
    plt.plot(x, my_model)
    remind = tk.Label(root, text=f"b: {slope:.3f} 拟合度: {r:.3f} a: {intercept:3f}(只取小数点后三位）")
    remind.pack()
    plt.show()


def clear_():
    """clear the list"""
    x.clear()
    y.clear()


x_ip = tk.Spinbox(root, from_=5, to=100, increment=0.1, textvariable=x_)
x_ip.pack()
y_ip = tk.Spinbox(root, from_=5, to=100, increment=0.1, textvariable=y_)
y_ip.pack()
start_button = tk.Button(root, text="Start")
start_button.bind("<Button-1>", lambda e: linregress(x, y))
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

