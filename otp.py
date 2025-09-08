import random
from tkinter import*
ot=Tk()
def submit():
    mylabel=Label(ot,text="otp generation")
    mylabel.pack()
but=Button(ot,text="submit",padx=30,pady=30,command=submit)
but.pack()
otp=random.randint(100000,999999)
print("your otp is here",otp)
entered_otp=int(input("enter your otp"))
if otp==entered_otp:
    print(entered_otp,"✅ vaild your otp")
else:
    print(entered_otp,"❌ check your otp once")
user=Entry(ot)
user.pack()
ot.mainloop()
