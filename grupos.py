import tkinter as tk
from tkinter import END,messagebox,ttk


class Grupos:
    typ = 0
    def __init__(self, dbgrupos):
        self.dbgrupos_instance = dbgrupos
        self.root = tk.Toplevel()  # Using Toplevel to open a new window
        self.root.config(width=500, height=500)
        self.root.title("Control Escolar")

        self.button_frame = tk.Frame(self.root)
        self.button_frame.place(y=300)
        
        # Label and Entry widgets
        lbId = tk.Label(self.root, text="ID:")
        lbId.place(x=10, y=10)

        self.txId = tk.Entry(self.root)
        self.txId.place(x=10, y=30)
        self.txId.config(state="disabled")

        lbNombre = tk.Label(self.root,text="Nombre")
        lbNombre.place(x=10,y=50) 
        self.txNombre=tk.Entry(self.root, width=30)
        self.txNombre.place(x=10,y=70)
        self.txNombre.config(state="disabled")

        lbFecha = tk.Label(self.root,text="Fecha")
        lbFecha.place(x=10,y=90)
        self.cbFecha=ttk.Combobox(self.root, width=15, values=["L - Mi", "M - J"])
        self.cbFecha.place(x=10,y=110)
        self.cbFecha.config(state="disabled")

        lbEdificio = tk.Label(self.root,text="Edificio")
        lbEdificio.place(x=10,y=130)
        self.cbEdificio=ttk.Combobox(self.root, width=5)
        self.cbEdificio.place(x=10,y=150)
        self.cbEdificio.config(state="disabled")
        self.cbEdificio.bind("<<ComboboxSelected>>", self.update_aulas)

        lbAula = tk.Label(self.root,text="Aula")
        lbAula.place(x=80,y=130)
        self.cbAula=ttk.Combobox(self.root, width=5)
        self.cbAula.place(x=80,y=150)
        self.cbAula.config(state="disabled")

        lbCarrera = tk.Label(self.root,text="Carrera")
        lbCarrera.place(x=10,y=170)
        self.cbCarrera=ttk.Combobox(self.root,state="normal", width=15)
        self.cbCarrera.place(x=10,y=190)
        self.cbCarrera.config(state="disabled")
        self.cbCarrera.bind("<<ComboboxSelected>>", self.update_materias)

        lbMateria = tk.Label(self.root,text="Materia")
        lbMateria.place(x=150,y=170)
        self.cbMateria=ttk.Combobox(self.root,state="normal")
        self.cbMateria.place(x=150,y=190)
        self.cbMateria.config(state="disabled")
        self.cbMateria.bind("<<ComboboxSelected>>", self.update_maestros)

        lbMaestro = tk.Label(self.root,text="Maestro")
        lbMaestro.place(x=10,y=210)
        self.cbMaestro=ttk.Combobox(self.root,state="normal", width=15)
        self.cbMaestro.place(x=10,y=230)
        self.cbMaestro.config(state="disabled")

        lbHorario = tk.Label(self.root,text="Horario")
        lbHorario.place(x=150,y=210)
        self.cbHorario=ttk.Combobox(self.root,state="normal", width=15)
        self.cbHorario.place(x=150,y=230)
        self.cbHorario.config(state="disabled")

        lbAlumnos = tk.Label(self.root,text="Alumnos")
        lbAlumnos.place(x=10,y=250)
        self.sbAlumnos=tk.Spinbox(self.root,state="normal", width=5, from_=20, to=40)
        self.sbAlumnos.place(x=10,y=270)
        self.sbAlumnos.config(state="disabled")

        lbSearch = tk.Label(self.root,text="Ingrese ID de busqueda")
        lbSearch.place(x=250,y=10)
        self.txSearch=tk.Entry(self.root, width=30)
        self.txSearch.place(x=250,y=30)
        self.txSearch.config(state="normal")

        self.btnNuevo=tk.Button(self.button_frame,text="Nuevo",command=self.nuevo)
        self.btnNuevo.pack(side=tk.LEFT, padx=5)

        self.btnSalvar=tk.Button(self.button_frame,text="Salvar",command=self.call_to_save)
        self.btnSalvar.pack(side=tk.LEFT, padx=5)
        self.btnSalvar.config(state="disabled")

        self.btnCancel=tk.Button(self.button_frame,text="Cancelar",command=self.cancel)
        self.btnCancel.pack(side=tk.LEFT, padx=5)
        self.btnCancel.config(state="disabled")

        self.btnEditar=tk.Button(self.button_frame,text="Editar",command=self.call_to_update)
        self.btnEditar.pack(side=tk.LEFT, padx=5)
        self.btnEditar.config(state="disabled")

        self.btnEliminar=tk.Button(self.button_frame,text="Eliminar",command=self.call_to_delete,bg="red", fg="white")
        self.btnEliminar.pack(side=tk.LEFT, padx=5)
        self.btnEliminar.config(state="disabled") 

        self.btnBuscar=tk.Button(self.root,text="Ir a Buscar",command=self.call_to_search)
        self.btnBuscar.place(x=250,y=50)
        self.root.mainloop()

    def getId_s(self):
        return self.txSearch.get()
    
    def getId(self):
        return self.txId.get()
    
    def setId(self, value):
        self.txId.delete(0, END)
        self.txId.insert(0, value)

    def setNombre(self, value):
        self.txNombre.delete(0, END)
        self.txNombre.insert(0, value)

    def setAlumnos(self, value):
        self.sbAlumnos.delete(0, END)
        self.sbAlumnos.insert(0, value)
        
    def call_to_save(self):
        if not self.txNombre.get() or not self.cbEdificio.get() or not self.cbHorario.get() or not self.cbAula.get() or not self.cbCarrera.get() or not self.cbEdificio.get() or not self.cbFecha.get() or not self.cbMaestro.get() or not self.cbMateria.get() or int(self.sbAlumnos.get()) < 20:
            print("ERROR")
            return
        fecha = self.cbFecha.get()
        i = self.cbEdificio.current()
        edificio_id = self.edificios_ids[i]
        i = self.cbAula.current()
        aula_id = self.aulas_ids[i]
        i = self.cbCarrera.current()
        carrera_id = self.carreras_ids[i]
        i = self.cbMateria.current()
        materia_id = self.materias_ids[i]
        i = self.cbMaestro.current()
        maestro_id = self.maestros_ids[i]
        i = self.cbHorario.current()
        horario_id = self.horarios_ids[i]
        if self.typ == 1:
            self.dbgrupos_instance.save(self, fecha, edificio_id, aula_id, carrera_id, materia_id, maestro_id, horario_id)
        elif self.typ == 2:
            self.dbgrupos_instance.edit(self, fecha, edificio_id, aula_id, carrera_id, materia_id, maestro_id, horario_id)
        self.cancel()

    def call_to_delete(self):
        self.dbgrupos_instance.remove(self)
        self.cancel()

    def call_to_update(self):
        self.typ = 2
        self.habilitar_entradas()
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_edificios()
        self.update_carreras()
        self.update_horarios()
        self.update_aulas_no_event()
        self.update_materias_no_event()
        self.update_maestros_no_event()

    def call_to_search(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.sbAlumnos.config(state="normal")
        if not self.dbgrupos_instance.search(self):
            self.cancel()
            return
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnEditar.config(state="normal")
        self.btnEliminar.config(state="normal")
        
    def deshabilitar_botones(self):
        self.btnCancel.config(state="disabled")
        self.btnEditar.config(state="disabled")
        self.btnSalvar.config(state="disabled")
        self.btnNuevo.config(state="disabled")
        self.btnEliminar.config(state="disabled")

    def deshabilitar_entradas(self):
        self.cbEdificio.config(state="disabled")
        self.txNombre.config(state="disabled")
        self.cbFecha.config(state="disabled")
        self.cbCarrera.config(state="disabled")
        self.cbAula.config(state="disabled")
        self.cbHorario.config(state="disabled")
        self.cbMaestro.config(state="disabled")
        self.sbAlumnos.config(state="disabled")
        self.cbMateria.config(state="disabled")
        
    def habilitar_entradas(self):
        self.cbEdificio.config(state="readonly")
        self.txNombre.config(state="normal")
        self.cbFecha.config(state="readonly")
        self.cbCarrera.config(state="readonly")
        self.cbHorario.config(state="readonly")
        self.sbAlumnos.config(state="readonly")

    def update_id(self):
        self.txId.config(state="normal")
        self.setId(self.dbgrupos_instance.getMaxId())
        self.txId.config(state="disabled")

    def update_carreras(self):
        query = self.dbgrupos_instance.getCarreras()
        self.carreras_ids = [x[0] for x in query]
        self.carreras_nombres = [x[1] for x in query]
        self.cbCarrera.config(values=self.carreras_nombres)

    def update_edificios(self):
        query = self.dbgrupos_instance.getEdificios()
        self.edificios_ids = [x[0] for x in query]
        self.edificios_nombres = [x[1] for x in query]
        self.cbEdificio.config(values=self.edificios_nombres)     

    def update_aulas(self, event):
        self.cbAula.set('')
        self.cbAula.config(state="readonly")
        i = self.cbEdificio.current()
        edificio_id = self.edificios_ids[i]
        query = self.dbgrupos_instance.getAulas(edificio_id)
        self.aulas_ids = [x[0] for x in query]
        self.aulas_nombres = [x[1] for x in query]
        self.cbAula.config(values=self.aulas_nombres)

    def update_aulas_no_event(self):
        self.cbAula.config(state="readonly")
        i = self.cbEdificio.current()
        edificio_id = self.edificios_ids[i]
        query = self.dbgrupos_instance.getAulas(edificio_id)
        self.aulas_ids = [x[0] for x in query]
        self.aulas_nombres = [x[1] for x in query]
        self.cbAula.config(values=self.aulas_nombres)
        if len(self.aulas_ids) < 1:
            self.cbAula.set('')    

    def update_materias(self, event):
        self.cbMateria.set('')
        self.cbMateria.config(state="readonly")
        i = self.cbCarrera.current()
        Carrera_id = self.carreras_ids[i]
        query = self.dbgrupos_instance.getMaterias(Carrera_id)
        self.materias_ids = [x[0] for x in query]
        self.materias_nombres = [x[1] for x in query]
        self.cbMateria.config(values=self.materias_nombres)

    def update_materias_no_event(self):
        i = self.cbCarrera.current()
        Carrera_id = self.carreras_ids[i]
        query = self.dbgrupos_instance.getMaterias(Carrera_id)
        self.materias_ids = [x[0] for x in query]
        self.materias_nombres = [x[1] for x in query]
        self.cbMateria.config(values=self.materias_nombres)
        if len(self.materias_ids) < 1:
            self.cbMateria.set('')    

    def update_maestros(self, event):
        self.cbMaestro.set('')
        self.cbMaestro.config(state="readonly")
        i = self.cbMateria.current()
        materia_id = self.materias_ids[i]
        query = self.dbgrupos_instance.getMaestros(materia_id)
        self.maestros_ids = [x[0] for x in query]
        self.maestros_nombres = [x[1] for x in query]
        self.cbMaestro.config(values=self.maestros_nombres)

    def update_maestros_no_event(self):
        i = self.cbMateria.current()
        materia_id = self.materias_ids[i]
        query = self.dbgrupos_instance.getMaestros(materia_id)
        self.maestros_ids = [x[0] for x in query]
        self.maestros_nombres = [x[1] for x in query]
        self.cbMaestro.config(values=self.maestros_nombres)        
        if len(self.maestros_nombres) < 1:
            self.cbMaestro.set('')         

    def update_horarios(self):
        query = self.dbgrupos_instance.getHorarios()
        self.horarios_ids = [x[0] for x in query]
        self.horarios_horas = [x[1] for x in query]
        self.cbHorario.config(values=self.horarios_horas)

    def nuevo(self):
        self.typ = 1
        self.deshabilitar_botones()
        self.habilitar_entradas()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_id()
        self.update_edificios()
        self.update_carreras()
        self.update_horarios()

    def cancel(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.sbAlumnos.config(state="normal")
        self.limpiar()
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnNuevo.config(state="normal")

    def limpiar(self):
        self.txId.delete(0, END)
        self.txNombre.delete(0, END)
        self.cbFecha.set('')
        self.cbEdificio.set('')
        self.cbCarrera.set("")
        self.cbAula.set("")
        self.cbHorario.set("")
        self.cbMaestro.set("")
        self.setAlumnos(20)
        self.cbMateria.set("")