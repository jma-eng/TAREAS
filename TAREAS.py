import tkinter as tk
from tkinter import messagebox

class ListaTareasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        # Lista interna para guardar tareas (texto, estado)
        self.tareas = []

        # =========================
        # Entrada de texto
        # =========================
        self.entry_tarea = tk.Entry(root, width=40)
        self.entry_tarea.pack(pady=10)

        # Evento: presionar Enter para añadir tarea
        self.entry_tarea.bind("<Return>", self.añadir_tarea_evento)

        # =========================
        # Listbox para mostrar tareas
        # =========================
        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack(pady=10)

        # Evento opcional: doble clic para completar
        self.listbox.bind("<Double-Button-1>", self.marcar_completada_evento)

        # =========================
        # Botones
        # =========================
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        btn_añadir = tk.Button(frame_botones, text="Añadir Tarea", command=self.añadir_tarea)
        btn_añadir.grid(row=0, column=0, padx=5)

        btn_completar = tk.Button(frame_botones, text="Marcar como Completada", command=self.marcar_completada)
        btn_completar.grid(row=0, column=1, padx=5)

        btn_eliminar = tk.Button(frame_botones, text="Eliminar Tarea", command=self.eliminar_tarea)
        btn_eliminar.grid(row=0, column=2, padx=5)

    # =========================
    # FUNCIONES PRINCIPALES
    # =========================

    def añadir_tarea(self):
        tarea = self.entry_tarea.get().strip()

        if tarea == "":
            messagebox.showwarning("Advertencia", "No puedes añadir una tarea vacía.")
            return

        # Guardamos tarea como diccionario
        self.tareas.append({"texto": tarea, "completada": False})

        self.actualizar_listbox()
        self.entry_tarea.delete(0, tk.END)

    def añadir_tarea_evento(self, event):
        self.añadir_tarea()

    def marcar_completada(self):
        seleccion = self.listbox.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona una tarea.")
            return

        index = seleccion[0]

        # Cambiamos estado
        self.tareas[index]["completada"] = not self.tareas[index]["completada"]

        self.actualizar_listbox()

    def marcar_completada_evento(self, event):
        self.marcar_completada()

    def eliminar_tarea(self):
        seleccion = self.listbox.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona una tarea.")
            return

        index = seleccion[0]

        # Eliminamos de la lista
        del self.tareas[index]

        self.actualizar_listbox()

    # =========================
    # ACTUALIZAR LISTBOX
    # =========================
    def actualizar_listbox(self):
        self.listbox.delete(0, tk.END)

        for tarea in self.tareas:
            texto = tarea["texto"]

            if tarea["completada"]:
                texto = "✔ " + texto  # Indicador visual

            self.listbox.insert(tk.END, texto)


# =========================
# EJECUCIÓN
# =========================
if __name__ == "__main__":
    root = tk.Tk()
    app = ListaTareasApp(root)
    root.mainloop()