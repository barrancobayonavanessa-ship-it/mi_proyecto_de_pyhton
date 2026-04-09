#Intento de calculadora mas avanzada

import tkinter 

ventana = tkinter.Tk()
ventana.title('calculadora')
ventana.geometry('300x400')
ventana.config(bg="#FF00CC")

#el frame me sirvio para separa pack de grid 

frame_pantalla = tkinter.Frame(ventana)
frame_pantalla.config(bg="#FF00CC")
frame_pantalla.pack(pady=10 , fill='both')

pantalla = tkinter.Entry(frame_pantalla, width=15 , font=("Comic Sans MS", 30), justify="right",  bg="#E16AAB")
pantalla.pack(fill='both',padx=10 ,)

    
frame_botones = tkinter.Frame(ventana)  
frame_botones.config(bg="#FF00CC")
frame_botones.pack(expand=True , fill='both')

# Estos dos me ayudo a configurar el grid para  que los botones crezcan por igual 

for i in range (4) :
    frame_botones.columnconfigure(i , weight=2)
for i in range (5) :
    frame_botones.rowconfigure(i , weight= 2)
    
#funcion def para que aparezca el numero 

def numero (valor) :
    ingresar_el_numero = pantalla.get()
    texto_doble = ingresar_el_numero + str(valor)
    pantalla.delete(0, tkinter.END)       
    pantalla.insert(0, texto_doble)
    
#funcion def para que cuando ponga un valor de operacion y ponga otro me borre el anterior 
#ej : 12+ y ahora pongo menos 12- me quede asi y no asi 12+-
    
def operaciones (operacion) :
    ingresar_1operacion = pantalla.get()
    
    if ingresar_1operacion != '' :
        if ingresar_1operacion[-1] in "+-x÷":
            ingresar_1operacion = ingresar_1operacion[:-1]
            
    ingresar_1operacion = ingresar_1operacion + operacion 
    
    pantalla.delete(0, tkinter.END)       
    pantalla.insert(0, ingresar_1operacion)

#funcion para eliminar todo de la pantalla

def borrar123() :
    pantalla.delete(0,tkinter.END)
    
#funcion paara calcular lo que aprace en pantalla
    
def calcular() :
    calculando= pantalla.get()
    calculando =  calculando.replace( '÷' , '/')
    calculando = calculando.replace('x','*')
    
    if calculando[-1] in "+-x÷":
     calculando= calculando[:-1]
    
    try:
       resultado =eval(calculando)
       if isinstance(resultado, float):
        resultado = f"{resultado:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
       else:
        resultado = f"{resultado:,}".replace(",", ".")
      
    except:
       resultado = "Error"
       
       
    pantalla.delete(0, tkinter.END)
    pantalla.insert(0, resultado)
    
#funcion solo para eliminar numero por numero            
            
def borrar () :
    contenido = pantalla.get()
    if contenido:
      pantalla.delete(len(contenido)-1, tkinter.END)
    
    
    

# Fila 0
boton1 = tkinter.Button(frame_botones, text='1', font=("Comic Sans MS",10,'bold'), command = lambda : numero (1))
boton1.grid(row=0, column=0,sticky="nsew", padx=2, pady=2)

boton2 = tkinter.Button(frame_botones, text='2',font=("Comic Sans MS", 10 ,'bold'), command = lambda : numero (2))
boton2.grid(row=0, column=1 ,sticky="nsew", padx=2, pady=2)

boton3 = tkinter.Button(frame_botones, text='3', font=("Comic Sans MS",10,'bold'),command = lambda : numero (3))
boton3.grid(row=0, column=2 , sticky="nsew", padx=2, pady=2)

boton_borrar = tkinter.Button(frame_botones, text='⌫', bg="#FF00D9", fg = 'white', font=("Comic Sans MS",10,'bold'),command= lambda : borrar())
boton_borrar.grid(row=0, column=3 ,sticky="nsew", padx=2, pady=2)

# Fila 1
boton4 = tkinter.Button(frame_botones, text='4', font=("Comic Sans MS",10,'bold'),command = lambda : numero (4))
boton4.grid(row=1, column=0 , sticky="nsew", padx=2, pady=2)

boton5 = tkinter.Button(frame_botones, text='5', font=("Comic Sans MS",10,'bold'),command = lambda : numero (5))
boton5.grid(row=1, column=1 , sticky="nsew", padx=2, pady=2)

boton6 = tkinter.Button(frame_botones, text='6', font=("Comic Sans MS",10,'bold'),command = lambda : numero (6))
boton6.grid(row=1, column=2 , sticky="nsew", padx=2, pady=2)

boton_suma = tkinter.Button(frame_botones, text='+', bg="#FF64E8", fg= 'white', font=("Comic Sans MS",10,'bold') , command= lambda : operaciones ('+') )
boton_suma.grid(row=1, column=3 , sticky="nsew", padx=2, pady=2)

# Fila 2
boton7 = tkinter.Button(frame_botones, text='7', font=("Comic Sans MS",10,'bold'),command = lambda : numero (7))
boton7.grid(row=2, column=0 ,sticky="nsew", padx=2, pady=2)

boton8 = tkinter.Button(frame_botones, text='8', font=("Comic Sans MS",10,'bold'),command = lambda : numero (8))
boton8.grid(row=2, column=1 ,sticky="nsew", padx=2, pady=2)

boton9 = tkinter.Button(frame_botones, text='9', font=("Comic Sans MS",10,'bold'),command = lambda : numero (9))
boton9.grid(row=2, column=2, sticky="nsew", padx=2, pady=2)

boton_resta = tkinter.Button(frame_botones, text='-', bg="#FF64E8", fg= 'white', font=("Comic Sans MS",10,'bold'), command= lambda : operaciones('-'))
boton_resta.grid(row=2, column=3, sticky="nsew", padx=2, pady=2)

# Fila 3

boton_punto = tkinter.Button(frame_botones, text='.', bg="#FF64E8", fg= 'white', font=("Comic Sans MS",10,'bold'),command = lambda : numero ('.'))
boton_punto.grid(row=3, column=1,sticky="nsew", padx=2, pady=2 )

boton_division = tkinter.Button(frame_botones, text='÷', bg="#FF64E8", fg= 'white', font=("Comic Sans MS",10,'bold'), command= lambda : operaciones('÷'))
boton_division.grid(row=3, column=2,sticky="nsew", padx=2, pady=2)

boton_multiplicacion = tkinter.Button(frame_botones, text='x' , bg="#FF64E8", fg= 'white', font=("Comic Sans MS",10,'bold'), command= lambda : operaciones('x'))
boton_multiplicacion.grid(row=3, column=3, sticky="nsew", padx=2, pady=2)

# Fila 4

boton0 = tkinter.Button(frame_botones, text='0',  font=("Comic Sans MS",10,'bold'),command = lambda : numero (0))
boton0.grid(row=3, column=0, rowspan =2,sticky="nsew", padx=2, pady=2)

boton_clear = tkinter.Button(frame_botones, text='C',width=5 , bg="#FF00D9", fg = 'white', font=("Comic Sans MS",10,'bold'), command= borrar123 )
boton_clear.grid(row=4, column=3 , sticky="nsew", padx=2, pady=2)

boton_igual = tkinter.Button(frame_botones, text='=', bg="#EE8ADF", fg = 'white', font=("Comic Sans MS",10,'bold'),command= calcular)
boton_igual.grid(row=4, column=1, columnspan=2 ,sticky="nsew", padx=2, pady=2)


ventana.mainloop()