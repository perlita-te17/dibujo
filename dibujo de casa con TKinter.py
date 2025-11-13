import tkinter as tk

def dibujar_casa(canvas):
    """Dibuja la escena de la casa en el canvas."""
    # Coordenadas base
    x_base, y_base = 200, 300
    ancho_casa, alto_casa = 200, 150
    
    # Colores
    color_cielo = '#b0e0e6' # Azul claro
    color_pasto = '#4a90e2' # Verde/Azul para contrastar con el fondo azul, como en la imagen
    color_pared = '#f5f5dc' # Beige
    color_techo = '#ff8c00' # Naranja oscuro
    color_puerta = '#8b4513' # Marrón
    color_sol = '#ffdb58' # Amarillo
    color_nube = '#ffffff' # Blanco

    # Dibujar el cielo y el pasto (fondo)
    canvas.create_rectangle(0, 0, 600, 400, fill=color_cielo, outline="")
    canvas.create_rectangle(0, 400, 600, 600, fill=color_pasto, outline="")

    # Dibujar el sol (óvalo)
    canvas.create_oval(450, 50, 580, 180, fill=color_sol, outline="")

    # Dibujar nubes (óvalos/círculos)
    canvas.create_oval(80, 100, 160, 140, fill=color_nube, outline="")
    canvas.create_oval(120, 90, 220, 130, fill=color_nube, outline="")
    canvas.create_oval(150, 100, 230, 140, fill=color_nube, outline="")
    canvas.create_oval(200, 90, 280, 130, fill=color_nube, outline="")


    # Dibujar la base de la casa (rectángulo)
    canvas.create_rectangle(x_base, y_base, x_base + ancho_casa, y_base + alto_casa, fill=color_pared, outline="black")

    # Dibujar el techo (polígono/triángulo)
    canvas.create_polygon(x_base + ancho_casa/2, y_base - 50, 
                           x_base, y_base, 
                           x_base + ancho_casa, y_base, 
                           fill=color_techo, outline="black")

    # Dibujar la puerta (rectángulo)
    ancho_puerta, alto_puerta = 40, 80
    canvas.create_rectangle(x_base + ancho_casa/2 - ancho_puerta/2, y_base + alto_casa - alto_puerta, 
                           x_base + ancho_casa/2 + ancho_puerta/2, y_base + alto_casa, 
                           fill=color_puerta, outline="black")

    # Dibujar la ventana (rectángulo)
    ancho_ventana, alto_ventana = 30, 40
    canvas.create_rectangle(x_base + 30, y_base + 50, 
                           x_base + 30 + ancho_ventana, y_base + 50 + alto_ventana, 
                           fill="white", outline="black")

def limpiar_canvas(canvas):
    """Borra todos los elementos del canvas."""
    canvas.delete("all")

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title("Casita con Tkinter")
ventana.geometry("600x600")

# Crear el widget Canvas para dibujar fondo
canvas = tk.Canvas(ventana, bg="white", width=600, height=500) 
canvas.pack()


# El botón "Dibujar Casita" llama a la función dibujar_casa, pasando el canvas como argumento
btn_dibujar = tk.Button(ventana, text="Dibujar Casita", command=lambda: dibujar_casa(canvas))
btn_dibujar.pack(side=tk.LEFT, padx=10, pady=10)


btn_limpiar = tk.Button(ventana, text="Limpiar", command=lambda: limpiar_canvas(canvas))
btn_limpiar.pack(side=tk.RIGHT, padx=10, pady=10)

# Iniciar la aplicación
ventana.mainloop()
