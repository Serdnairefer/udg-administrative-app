import tkinter as tk
from tkinter import ttk

class Itinerario:
    def __init__(self, obj, root, carrera_id):
        self.instancia_maestro = obj 
        self.carrera_id = carrera_id
        self.root = tk.Toplevel(root)
        self.root.title("Itinerario")
        self.btnBorrar = tk.Button(self.root, text="Borrar", command=self.delete_row)
        self.btnBorrar.pack(padx = 5, side = tk.LEFT)
        self.btnAgregar = tk.Button(self.root, text="Agregar", command=self.add_row)
        self.btnAgregar.pack(padx = 5, side = tk.LEFT)
        self.table = ttk.Treeview(self.root, columns=("col1"))
        self.table.heading("#0", text="Materia ID")
        self.table.heading("col1", text="Nombre materia")
        
        self.table.column("#0", width=100)
        self.table.column("col1", width=150)
        self.table.pack(side=tk.LEFT, padx=5)

        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(side=tk.RIGHT, padx=20)
        self.button_frame_up = tk.Frame(self.button_frame)
        self.button_frame_up.pack(side=tk.TOP, pady=20)
        self.lbMaterias = tk.Label(self.button_frame_up, text="Materias:")
        self.lbMaterias.pack(side=tk.LEFT)
        self.cbMaterias = ttk.Combobox(self.button_frame_up, width = 15, state="readonly")
        self.cbMaterias.pack(side=tk.LEFT)
        self.update_itinerario()
        self.update_materias()
        
    def update_itinerario(self):
        query = self.instancia_maestro.call_to_get_itinerario()
        if not query:
            return
        self.materias_ids = [x[0] for x in query]
        self.materias_nombres = []
        for x in self.materias_ids:
            query = self.instancia_maestro.call_to_get_materias(x, 1)
            self.materias_nombres.append(query[0])
        for i in range(len(self.materias_ids)):
            materia_id = self.materias_ids[i]
            materia_nombre = self.materias_nombres[i]
            row_data = []
            row_data.append(materia_nombre)
            self.table.insert("", "end", text=f"{materia_id}", values=row_data)
            
    def update_materias(self):
        query = self.instancia_maestro.call_to_get_materias(self.carrera_id, 2)
        self.materias_ids = [x[0] for x in query]
        self.materias_nombres = [x[1] for x in query]
        self.cbMaterias.config(values=self.materias_nombres)

    def update_grupos(self, event):
        self.cbGrupos.set('')
        self.cbGrupos.config(state="readonly")
        i = self.cbMaterias.current()
        materia_id = self.materias_ids[i]
        query = self.instancia_maestro.call_to_get_grupos(materia_id)
        self.grupos_ids = [x[0] for x in query]
        self.grupos_nombres = [x[1] for x in query]
        self.grupos_fechas = [x[2] for x in query]
        self.grupos_edificios = [x[3] for x in query]
        self.grupos_aulas = [x[4] for x in query]
        self.grupos_maestros = [x[7] for x in query]
        self.grupos_horarios = [x[8] for x in query]
        self.cbGrupos.config(values=self.grupos_nombres)

    def save_maestro_grupo(self, mip):
        self.instancia_maestro.call_to_save_maestro_grupo(mip)
        self.cbMaterias.set('')

    def delete_row(self):
        entrada = self.table.focus()
        if entrada == '':
            print("SELECCIONAR SECCION A BORRAR")
            return
        curItem = self.table.item(entrada)
        materia_id = curItem['text']
        self.instancia_maestro.call_to_delete_maestro_grupo(materia_id)
        self.table.delete(entrada)
        self.update_materias()
        self.cbMaterias.set('')

    def destroy(self):
        self.root.destroy()

    def get_row_data(self, eid, aid, hid, mid, materia_id = 0):
        query = self.instancia_maestro.call_to_get_data(eid, aid, hid, mid, materia_id)
        return query
    
    def add_row(self):
        if not self.cbMaterias.get():
            print("SELECCIONAR MATERIA")
            return
        #Not need to query
        materia = self.cbMaterias.get()
        x = self.cbMaterias.current()
        materia_id = self.materias_ids[x]
        row_data = []
        row_data.append(materia)
        if not self.instancia_maestro.call_to_get_itinerario_duplicates(materia_id):
            return
        self.table.insert("", "end", text=f"{materia_id}", values=row_data)
        self.save_maestro_grupo(materia_id)

    def delete(self):
        for i in self.table.get_children():
            self.table.delete(i)