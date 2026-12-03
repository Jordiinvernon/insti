from tkinter import *

ventana = Tk()
ventana.title('Formulari de Jordi')
ventana.geometry('400x200')
ventana.config(bg='blue')
ventana.iconbitmap('ico.ico')

pantalla = Frame(ventana, bg='pink')
pantalla.pack()

nombre = Label(pantalla, text='Quina és la teva edad?')
nombre.grid(row=0, column=0, sticky='w')

textoNombre = Entry(pantalla, bg='lightyellow', fg='red')
textoNombre.grid(row=0, column=1)

apellidos = Label(pantalla, text='El teu nom?')
apellidos.grid(row=1, column=0, sticky='w')

textoApellidos = Entry(pantalla, bd=3)
textoApellidos.grid(row=1, column=1)

edad = Label(pantalla, text='Quin es el teu color preferit?')
edad.grid(row=2, column=0, sticky='w')

textoEdad = Entry(pantalla)
textoEdad.grid(row=2, column=1)

ciudad = Label(pantalla, text='Contrasenya?')
ciudad.grid(row=3, column=0, sticky='w')

textoCiudad = Entry(pantalla, show='*')
textoCiudad.grid(row=3, column=1)


ventana.mainloop()