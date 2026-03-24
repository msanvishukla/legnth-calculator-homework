from tkinter import *
w = Tk()
w.title("Length Converter App")
w.geometry("400x400")
def handle_keypress(event):
    print(event.char)
w.bind("<Key>",handle_keypress)
def handle_click(event):
    user = int(input("What number do you want to convert in to centimetres?"))
    answer = user*2.54
    print(answer)    
b = Button(text = "To caluclate press here")
b.pack()
b.bind("<Button-1>",handle_click)
w.mainloop()