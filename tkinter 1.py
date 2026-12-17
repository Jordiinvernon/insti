from tkinter import *

ventana = Tk()
ventana.title('Ventana de Jordi')
ventana.geometry('420x380')
ventana.iconbitmap('123.ico')



basura = PhotoImage(file='ico (3).png').subsample(7)
dinero = PhotoImage(file='ico (4).png').subsample(7)
azul_imagen = PhotoImage(file='ico (5).png').subsample(7)


azul = Frame(ventana, bg='blue', cursor='cross')
azul.place(x=10, y=10, width=400, height=150)
Label(azul, text='¡Bienvenido a mi ventana!', bg='blue', fg='white').pack()
Label(azul, image=azul_imagen).pack()

amarillo = Frame(ventana, bg='yellow', cursor='hand2')
amarillo.place(x=10, y=170, width=195, height=200)
Label(amarillo, text='Este es el color amarillo.', bg='yellow').pack()
Label(amarillo, image=basura).pack()

rojo = Frame(ventana, bg='red', cursor='watch')
rojo.place(x=215, y=170, width=195, height=200)
Label(rojo, text='Este es el color rojo.', bg='red', fg='white').pack()
Label(rojo, image=dinero).pack()

ventana.mainloop()

