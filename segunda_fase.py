# Importando librerias 
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# constantes globales
contrasenia_generica = 4682
autor_aplicacion = "Lina Maria Ortega Imbus"
nombre_aplicacion = "Gestion de Empleados"

# valor de trabajo por dia
trabajos = {
    "servicios_generales": 40000,
    "administrativo": 50000,
    "electricista": 60000,
    "mecanico": 80000,
    "soldador": 90000
}

# clase principal GestionEmpleados

class GestionEmpleados:

    def __init__(self, identificacion, nombre, genero, cargo, dias, fecha, valor_dia):

        self.identificacion = identificacion
        self.nombre = nombre
        self.genero = genero
        self.cargo = cargo
        self.dias = dias
        self.fecha = fecha
        self.valor_dia = valor_dia

    def calcular_nomina(self):

        total = self.dias * self.valor_dia
        return total


# funciones del login

def alternar_clave():

    if entrada_clave.cget("show") == "*":
        entrada_clave.config(show="")
    else:
        entrada_clave.config(show="*")


def verificar_login():

    clave = entrada_clave.get()
    if clave == str(contrasenia_generica):
        messagebox.showinfo("Acceso", "Bienvenido al sistema")
        ventana_login.destroy()
        abrir_formulario()
    else:
        messagebox.showerror("Error", "Contraseña incorrecta")

# formulario principal

def abrir_formulario():

    global entrada_id, entrada_nombre, genero, combo_cargo
    global entrada_valor, entrada_dias, fecha

    ventana = tk.Tk()
    ventana.title("Registro de Empleados")
    ventana.geometry("450x500")

    tk.Label(ventana, text="Identificación").pack()
    entrada_id = tk.Entry(ventana)
    entrada_id.pack()

    tk.Label(ventana, text="Nombre Completo").pack()
    entrada_nombre = tk.Entry(ventana)
    entrada_nombre.pack()

    # Genero
    tk.Label(ventana, text="Genero").pack()

    genero = tk.StringVar()

    tk.Radiobutton(ventana, text="Masculino", variable=genero, value="Masculino").pack()
    tk.Radiobutton(ventana, text="Femenino", variable=genero, value="Femenino").pack()

    # Cargo
    tk.Label(ventana, text="Cargo").pack()

    combo_cargo = ttk.Combobox(ventana, values=list(trabajos.keys()))
    combo_cargo.pack()

    combo_cargo.bind("<<ComboboxSelected>>", actualizar_precio)

    # Valor x dia
    tk.Label(ventana, text="Valor día trabajo").pack()

    entrada_valor = tk.Entry(ventana, state="readonly")
    entrada_valor.pack()

    # Dias
    tk.Label(ventana, text="Dias trabajados").pack()

    entrada_dias = tk.Entry(ventana)
    entrada_dias.pack()

    # Feha automatica
    fecha = datetime.now().strftime("%d/%m/%Y")

    tk.Label(ventana, text=f"Fecha registro: {fecha}").pack(pady=10)

    # botones
    tk.Button(
        ventana,
        text="Guardar Registro",
        command=guardar_registro
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="Calcular Nomina / Mostrar Reporte",
        command=calcular_nomina
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="Salir",
        command=salir
    ).pack(pady=10)

    ventana.mainloop()

# Funciones del formulario

def actualizar_precio(event):

    seleccion = combo_cargo.get()

    if seleccion in trabajos:

        valor = trabajos[seleccion]

        entrada_valor.config(state="normal")
        entrada_valor.delete(0, tk.END)
        entrada_valor.insert(0, valor)
        entrada_valor.config(state="readonly")


def guardar_registro():

    messagebox.showinfo("Guardado", "Registro guardado correctamente")


def calcular_nomina():

    empleado = GestionEmpleados(

        entrada_id.get(),
        entrada_nombre.get(),
        genero.get(),
        combo_cargo.get(),
        int(entrada_dias.get()),
        fecha,
        int(entrada_valor.get())

    )

    total = empleado.calcular_nomina()

    messagebox.showinfo(
        "Reporte de Nomina",
        f"""
Identificación: {empleado.identificacion}

Nombre: {empleado.nombre}

Genero: {empleado.genero}

Cargo: {empleado.cargo}

Dias Trabajados: {empleado.dias}

Valor por Dia: {empleado.valor_dia}

Fecha Registro: {empleado.fecha}

TOTAL A PAGAR: ${total}
"""
    )


def salir():

    respuesta = messagebox.askyesno("Salir", "¿Desea salir del sistema?")

    if respuesta:
        exit()
 

# ventana login 

ventana_login = tk.Tk()

ventana_login.title("Login")
ventana_login.geometry("360x220")
ventana_login.resizable(False, False)

tk.Label(
    ventana_login,
    text=f"Aplicacion: {nombre_aplicacion}",
    font=("Arial", 12, "bold")
).pack(pady=10)

tk.Label(
    ventana_login,
    text=f"Autor: {autor_aplicacion}",
    font=("Arial", 12, "bold")
).pack()

tk.Label(
    ventana_login,
    text="Contraseña"
).pack(pady=10)

entrada_clave = tk.Entry(ventana_login, show="*", width=25)
entrada_clave.pack()

tk.Checkbutton(
    ventana_login,
    text="Mostrar contraseña",
    command=alternar_clave
).pack()

tk.Button(
    ventana_login,
    text="Ingresar al Sistema",
    command=verificar_login
).pack(pady=10)

ventana_login.mainloop()