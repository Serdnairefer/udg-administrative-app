import tkinter as tk
from tkinter import END,messagebox,ttk
import itinerario_maestros


class Maestros:
    typ = 0
    def __init__(self, dbmaestros, id):
        self.dbmaestros_instance = dbmaestros
        self.root = tk.Toplevel()  # Using Toplevel to open a new window
        self.root.config(width=500, height=270)
        self.root.title("Control Escolar")
        self.id = id

        self.button_frame = tk.Frame(self.root)
        self.button_frame.place(y=230)
        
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

        lbCorreo = tk.Label(self.root,text="Correo")
        lbCorreo.place(x=10,y=90)
        self.txCorreo=tk.Entry(self.root, width=30)
        self.txCorreo.place(x=10,y=110)
        self.txCorreo.config(state="disabled")

        lbEstudios = tk.Label(self.root,text="Estudios")
        lbEstudios.place(x=10,y=130)
        self.cbEstudios=ttk.Combobox(self.root, width=10, values=["Primaria", "Secundaria", "Bachillerato", "Licenciatura", "Maestria", "Doctorado"])
        self.cbEstudios.place(x=10,y=150)
        self.cbEstudios.config(state="disabled")

        lbCarrera = tk.Label(self.root,text="Carrera")
        lbCarrera.place(x=10,y=170)
        self.cbCarrera=ttk.Combobox(self.root,state="normal")
        self.cbCarrera.place(x=10,y=190)
        self.cbCarrera.config(state="disabled")

        self.lbSearch = tk.Label(self.root,text="Ingrese ID de busqueda")
        self.lbSearch.place(x=250,y=10)
        self.txSearch=tk.Entry(self.root, width=30)
        self.txSearch.place(x=250,y=30)
        self.txSearch.config(state="normal")

        self.btnSalvar=tk.Button(self.button_frame,text="Salvar",command=self.call_to_save)
        self.btnSalvar.pack(side=tk.LEFT, padx=5)
        self.btnSalvar.config(state="disabled")

        self.btnCancel=tk.Button(self.button_frame,text="Cancelar",command=lambda: self.cancel(self.id))
        self.btnCancel.pack(side=tk.LEFT, padx=5)
        self.btnCancel.config(state="disabled")

        self.btnEditar=tk.Button(self.button_frame,text="Editar",command=self.call_to_update)
        self.btnEditar.pack(side=tk.LEFT, padx=5)
        self.btnEditar.config(state="disabled")

        self.btnEliminar=tk.Button(self.button_frame,text="Baja",command=self.call_to_delete,bg="red", fg="white")
        self.btnEliminar.pack(side=tk.LEFT, padx=5)
        self.btnEliminar.config(state="disabled") 

        self.btnHorario=tk.Button(self.button_frame,text="Agenda",command=self.itinerario)
        self.btnHorario.pack(side=tk.LEFT, padx=80)
        self.btnHorario.config(state="disabled")

        self.btnBuscar=tk.Button(self.root,text="Ir a Buscar",command=self.call_to_search)
        self.btnBuscar.place(x=250,y=50)
        self.validate()
        self.root.mainloop()

    def validate(self):
        if self.id != 0:
            self.lbSearch.place_forget()
            self.txSearch.place_forget()
            self.btnBuscar.place_forget()
            self.btnEliminar.pack_forget()
            self.call_to_search(self.id)

    def getId_s(self):
        return self.txSearch.get()
    
    def getId(self):
        return self.txId.get()
    
    def setId(self, value):
        self.txId.delete(0, END)
        self.txId.insert(0, value)

    def getNombre(self):
        return self.txNombre.get()

    def setNombre(self, value):
        self.txNombre.delete(0, END)
        self.txNombre.insert(0, value)

    def getEstudios(self):
        return self.cbEstudios.get()

    def setEstudios(self, value):
        self.cbEstudios.set('')

    def getCorreo(self):
        return self.txCorreo.get()

    def setCorreo(self, value):
        self.txCorreo.delete(0, END)
        self.txCorreo.insert(0, value)

    def getCarrera(self):
        return self.cbCarrera.get()

    def setCarrera(self, value):
        self.cbCarrera.set(value)
        
    def call_to_save(self):
        if not self.txNombre.get() or not self.cbEstudios.get() or not self.txCorreo.get() or not self.cbCarrera.get():
            print("ERROR")
            return
        i = self.cbCarrera.current()
        carrera_id = self.carreras_ids[i]
        self.dbmaestros_instance.edit(self, carrera_id)
        self.cancel(self.id)

    def call_to_save_maestro_grupo(self, mid):
        maestro_id = self.getId()
        self.dbmaestros_instance.save(maestro_id, mid)

    def call_to_delete(self):
        query = self.dbmaestros_instance.remove(self)
        if query:
            self.call_to_domino()
        self.cancel()

    def call_to_delete_maestro_grupo(self, mid):
        maestro_id = self.getId()
        self.dbmaestros_instance.remove_materia_maestro(mid, maestro_id)

    def call_to_update(self):
        self.typ = 2
        self.habilitar_entradas()
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_carreras()

    def call_to_search(self, id = 0):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        query = self.dbmaestros_instance.search(self, id)
        if not query[0]:
            self.cancel()
            return
        self.carrera_id = query[1]
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnEliminar.config(state="normal")
        self.btnCancel.config(state="normal")
        self.btnEditar.config(state="normal")
        self.btnHorario.config(state="normal")

    def call_to_domino(self):
        mid = self.getId()
        self.dbmaestros_instance.domino(mid)

    def call_to_get_itinerario_duplicates(self, materia):
        mid = self.getId()
        query = self.dbmaestros_instance.getItinerario_duplicates(materia, mid)
        return query

    def call_to_get_itinerario(self):
        mid = self.getId()
        query = self.dbmaestros_instance.getItinerario(mid)
        return query    
    
    def call_to_get_materias(self, id, typ):
        if typ == 1:
            query = self.dbmaestros_instance.getMaterias_itinerario(id)
        elif typ == 2:
            query = self.dbmaestros_instance.getMaterias_oferta(id)
        return query
    
    def deshabilitar_botones(self):
        self.btnCancel.config(state="disabled")
        self.btnEditar.config(state="disabled")
        self.btnSalvar.config(state="disabled")
        self.btnHorario.config(state="disabled")
        self.btnEliminar.config(state="disabled")

    def deshabilitar_entradas(self):
        self.cbEstudios.config(state="disabled")
        self.txNombre.config(state="disabled")
        self.txCorreo.config(state="disabled")
        self.cbCarrera.config(state="disabled")

    def habilitar_entradas(self):
        self.cbEstudios.config(state="readonly")
        self.txNombre.config(state="normal")
        self.txCorreo.config(state="normal")
        self.cbCarrera.config(state="readonly")

    def update_id(self):
        self.txId.config(state="normal")
        self.setId(self.dbmaestros_instance.getMaxId())
        self.txId.config(state="disabled")

    def update_carreras(self):
        query = self.dbmaestros_instance.getCarreras()
        self.carreras_ids = [x[0] for x in query]
        self.carreras_nombres = [x[1] for x in query]
        self.cbCarrera.config(values=self.carreras_nombres)

    def cancel(self, id = 0):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.limpiar()
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        if id != 0:
            self.call_to_search(id)

    def limpiar(self):
        self.txId.delete(0, END)
        self.txNombre.delete(0, END)
        self.txCorreo.delete(0, END)
        self.cbEstudios.set('')
        self.cbCarrera.set("")

    def itinerario(self):
        if self.carrera_id == 0:
            print("maestro sin carrera")
            return
        itinerario_maestros.Itinerario(self, self.root, self.carrera_id)
        
        
    


