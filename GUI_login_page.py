from tkinter import *
from PIL import ImageTk,Image

root = Tk()
root.title('login page')
root.iconbitmap('flipkart.png')
root.geometry('350x500')
root.configure(background='#0096DC')
img=Image.open('flipkart.png')
# resized_img = img.resize(70,100)
# img = ImageTk.PhotoImage(resized_img)

img_label = Label(root,image=img)
img_label.pack()




root.mainloop()
