import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from gui.alumnos_vista import AlumnosView

def main():
    root = ttk.Window(themename="superhero")
    root.title("Gestión Universitaria")
    root.geometry("700x400")
    app = AlumnosView(master=root)
    app.mainloop()

if __name__ == "__main__":
    main()