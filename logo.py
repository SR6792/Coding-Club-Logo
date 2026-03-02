from tkinter import *

window = Tk()
window.title('Logo')
window.geometry('500x500')

window1 = Frame(window, bg='white', bd=4, relief="solid")
window1.place(x=125, y=150, width=240, height=200)

# Grid: 4 columns (58px each) x 3 rows (64px each) = 232x192 content area
# Letters (corners)
Label(window1, text='C', bg='white', fg='black', font=("Helvetica",20,"bold")).place(x=0, y=0, width=58, height=64)
Label(window1, text='O', bg='white', fg='black', font=("Helvetica",20,"bold")).place(x=174, y=0, width=58, height=64)
Label(window1, text='D', bg='white', fg='black', font=("Helvetica",20,"bold")).place(x=0, y=128, width=58, height=64)
Label(window1, text='E', bg='white', fg='black', font=("Helvetica",20,"bold")).place(x=174, y=128, width=58, height=64)

# Green Boxes (Left Side)
Label(window1, bg='#32CD32').place(x=58, y=0, width=58, height=64)
Label(window1, bg='#32CD32').place(x=0, y=64, width=58, height=64)
Label(window1, bg='#32CD32').place(x=58, y=128, width=58, height=64)

# Blue Boxes (Right Side)
Label(window1, bg='#00BFFF').place(x=116, y=0, width=58, height=64)
Label(window1, bg='#00BFFF').place(x=174, y=64, width=58, height=64)
Label(window1, bg='#00BFFF').place(x=116, y=128, width=58, height=64)

# Club label (spans center 2 columns in middle row)
Label(window1, text='Club', bg='white', fg='black', font=("Helvetica",15,"bold")).place(x=58, y=64, width=116, height=64)

window.mainloop()