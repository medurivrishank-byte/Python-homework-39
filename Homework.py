from tkinter import *
from tkinter import messagebox
window=Tk()
window.geometry("400x400")
window.title("Interest calculcator app")
lbl1=Label(window,text="Principle (starting amount):")
entry1=Entry()
lbl2=Label(window,text="Time (in years):")
entry2=Entry()
lbl3=Label(window,text="Rate of interest (%):")
entry3=Entry()
def calculate():
    p=float(entry1.get())
    t=float(entry2.get())
    r=float(entry3.get())
    si=(p*t*r)/100
    ci=p*(1+r/100)**t-p
    messagebox.showinfo("Simple interest and compound interst",f"The simple interest is {si} rupees and the compound interest is {ci} rupees")
btn=Button(window,text="Calculate",command=calculate)
lbl1.pack(pady=10)
entry1.pack(pady=10)
lbl2.pack(pady=10)
entry2.pack(pady=10)
lbl3.pack(pady=10)
entry3.pack(pady=10)
btn.pack(pady=10)
window.mainloop()