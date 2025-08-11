import tkinter as tk
window=tk.Tk()
window.title("Wlecome to tkninter")
window.geometry("400x500")
label1=tk.Label(window,text="Enter Your Name: ",fg="white",bg="black")
label1.pack(pady=10)
entry=tk.Entry(window)
entry.pack(pady=5)

display=tk.Label(window,text="",fg="blue")
display.pack(pady=10)

def hello():
    name=entry.get()
    display.config(text=f"Hello {name},  welcome to my tkinter window!!")

button=tk.Button(window,text="Submit", command=hello)
button.pack(pady=10)

window.mainloop()