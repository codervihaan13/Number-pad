from tkinter import *
window=Tk()
window.title("Tkinter window")
window.geometry("500x500")
list_1=[[9,8,7],[6,5,4],[3,2,1],['#',0,'*']]
for i in range(4):
    window.columnconfigure(i,weight=1,minsize=70)
    window.rowconfigure(i,weight=1,minsize=45)
    for j in range(3):
        frame=Frame(master=window,relief=SUNKEN,borderwidth=2)
        frame.grid(row=i,column=j)
        lbl=Label(master=frame,text=list_1[i][j],bg='white')
        lbl.pack(padx=3,pady=3)
window.mainloop()