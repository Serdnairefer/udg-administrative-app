import tkinter as tk
from tkinter import ttk

class Itinerario:
    def __init__(self, obj, root, carrera_id):
        self.instancia_alumno = obj
        self.carrera_id = carrera_id
        self.root = tk.Toplevel(root)
        self.root.title("Itinerario")
        self.btnBorrar = tk.Button(self.root, text="Borrar", command=self.delete_row)
        self.btnBorrar.pack(padx = 5, side = tk.LEFT)
        self.btnAgregar = tk.Button(self.root, text="Agregar", command=self.add_row)
        self.btnAgregar.pack(padx = 5, side = tk.LEFT)
        self.table = ttk.Treeview(self.root, columns=("col1", "col2", "col3", "col4", "col5", "col6", "col7" ))
        self.table.heading("#0", text="Seccion")
        self.table.heading("col1", text="Fechas")
        self.table.heading("col2", text="Edificio")
        self.table.heading("col3", text="Aula")
        self.table.heading("col4", text="Materia")
        self.table.heading("col5", text="Horario")
        self.table.heading("col6", text="Maestro")
        self.table.heading("col7", text="Grupo ID")
        
        self.table.column("#0", width=100)
        self.table.column("col1", width=100)
        self.table.column("col2", width=100)
        self.table.column("col3", width=100)
        self.table.column("col4", width=100)
        self.table.column("col5", width=100)
        self.table.column("col6", width=100)
        self.table.column("col7", width=100)
        self.table.pack(side=tk.LEFT, padx=5)

        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(side=tk.RIGHT, padx=20)
        self.button_frame_up = tk.Frame(self.button_frame)
        self.button_frame_up.pack(side=tk.TOP, pady=20)
        self.lbMaterias = tk.Label(self.button_frame_up, text="Materias:")
        self.lbMaterias.pack(side=tk.LEFT)
        self.cbMaterias = ttk.Combobox(self.button_frame_up, width = 15, state="readonly")
        self.cbMaterias.pack(side=tk.LEFT)
        self.cbMaterias.bind("<<ComboboxSelected>>", self.update_grupos)
        self.lbSecciones = tk.Label(self.button_frame, text="Secciones:")
        self.lbSecciones.pack(side=tk.LEFT)
        self.cbGrupos = ttk.Combobox(self.button_frame, width = 15, state="disabled")
        self.cbGrupos.pack(side=tk.LEFT)
        self.update_itinerario()
        self.update_materias()

    def update_itinerario(self):
        query = self.instancia_alumno.call_to_get_itinerario()
        if not query:
            return
        self.grupos_ids = [x[0] for x in query]
        self.grupos_nombres = []
        self.grupos_fechas = []
        self.grupos_edificios = []
        self.grupos_aulas = []
        self.grupos_materias = []
        self.grupos_horarios = []
        self.grupos_maestros = []
        for x in self.grupos_ids:
            query = self.instancia_alumno.call_to_get_alumno_grupos(x)
            self.grupos_nombres.append(query[0])
            self.grupos_fechas.append(query[1])
            self.grupos_edificios.append(query[2])
            self.grupos_aulas.append(query[3])
            self.grupos_materias.append(query[4])
            self.grupos_horarios.append(query[5])
            self.grupos_maestros.append(query[6])
        for i in range(len(self.grupos_ids)):
            #Not need to query
            fecha = self.grupos_fechas[i]
            seccion = self.grupos_nombres[i]
            grupo_id = self.grupos_ids[i]
            materia_id = self.grupos_materias[i]
            #Need to query
            edificio_id = self.grupos_edificios[i]
            aula_id = self.grupos_aulas[i]
            horario_id = self.grupos_horarios[i]
            maestro_id = self.grupos_maestros[i]
            #Function
            row_data = self.get_row_data(edificio_id, aula_id, horario_id, maestro_id, materia_id)
            row_data.insert(0, fecha)
            row_data.insert(6, grupo_id)
            self.table.insert("", "end", text=f"{seccion}", values=row_data)
            
    def update_materias(self):
        query = self.instancia_alumno.call_to_get_materias(self.carrera_id)
        self.materias_ids = [x[0] for x in query]
        self.materias_nombres = [x[1] for x in query]
        self.cbMaterias.config(values=self.materias_nombres)

    def update_grupos(self, event):
        self.cbGrupos.set('')
        self.cbGrupos.config(state="readonly")
        i = self.cbMaterias.current()
        materia_id = self.materias_ids[i]
        query = self.instancia_alumno.call_to_get_grupos(materia_id)
        self.grupos_ids = [x[0] for x in query]
        self.grupos_nombres = [x[1] for x in query]
        self.grupos_fechas = [x[2] for x in query]
        self.grupos_edificios = [x[3] for x in query]
        self.grupos_aulas = [x[4] for x in query]
        self.grupos_maestros = [x[7] for x in query]
        self.grupos_horarios = [x[8] for x in query]
        self.cbGrupos.config(values=self.grupos_nombres)

    def save_alumno_grupo(self, gip):
        self.instancia_alumno.call_to_save_alumno_grupo(gip)
        self.cbGrupos.set('')
        self.cbGrupos.config(state="disabled")

    def delete_row(self):
        entrada = self.table.focus()
        if entrada == '':
            print("SELECCIONAR SECCION A BORRAR")
            return
        curItem = self.table.item(entrada)
        grupo_id = curItem['values'][6]
        self.instancia_alumno.call_to_delete_alumno_grupo(grupo_id)
        self.table.delete(entrada)
        self.update_materias()
        self.cbGrupos.set('')
        self.cbGrupos.config(state="disabled")

    def destroy(self):
        self.root.destroy()

    def get_row_data(self, eid, aid, hid, mid, materia_id = 0):
        query = self.instancia_alumno.call_to_get_data(eid, aid, hid, mid, materia_id)
        return query
    
    def cupos(self, gid):
        query = self.instancia_alumno.call_to_get_cupos(gid)
        return query

    def add_row(self):
        if not self.cbGrupos.get() or not self.cbMaterias.get():
            print("ESPACIOS VACIOS")
            return
        i = self.cbGrupos.current()
        #Not need to query
        seccion = self.cbGrupos.get()
        materia = self.cbMaterias.get()
        x = self.cbMaterias.current()
        materia_id = self.materias_ids[x]
        fecha = self.grupos_fechas[i]
        grupo_id = self.grupos_ids[i]
        if not self.cupos(grupo_id):
            print("SIN CUPOS DISPONIBLES")
            return
        #Need to query
        edificio_id = self.grupos_edificios[i]
        aula_id = self.grupos_aulas[i]
        horario_id = self.grupos_horarios[i]
        maestro_id = self.grupos_maestros[i]
        #Function
        row_data = self.get_row_data(edificio_id, aula_id, horario_id, maestro_id)
        row_data.insert(0, fecha)
        row_data.insert(3, materia)
        row_data.insert(6, grupo_id)
        if not self.instancia_alumno.call_to_get_itinerario_duplicates(horario_id, materia_id, fecha):
            return
        self.table.insert("", "end", text=f"{seccion}", values=row_data)
        self.save_alumno_grupo(grupo_id)

    def delete(self):
        for i in self.table.get_children():
            self.table.delete(i)