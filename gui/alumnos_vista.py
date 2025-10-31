import tkinter as tk
from tkinter import ttk
from db.connection import get_connection

class AlumnosView(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack(expand=True, fill="both")
        self.create_widgets()

    def create_widgets(self):
        self.tabla = ttk.Treeview(self, columns=("ID", "Nombre", "Apellido", "Email"), show="headings")
        for col in ("ID", "Nombre", "Apellido", "Email"):
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=150)
        self.tabla.pack(expand=True, fill="both", padx=10, pady=10)

        boton = tk.Button(self, text="Cargar alumnos", command=self.cargar_alumnos)
        boton.pack(pady=10)

    def cargar_alumnos(self):
        conexion = get_connection()
        cursor = conexion.cursor()
        cursor.execute("SELECT id_alumno, nombre, apellido, email FROM alumno")
        registros = cursor.fetchall()
        conexion.close()

        # Limpiar tabla antes de cargar
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for fila in registros:
            self.tabla.insert("", tk.END, values=fila)