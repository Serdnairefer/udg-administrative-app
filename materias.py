import tkinter as tk
from tkinter import END,messagebox,ttk


class Materias:
    typ = 0
    def __init__(self, dbmaterias):
        self.dbmaterias_instance = dbmaterias
        self.root = tk.Toplevel()  # Using Toplevel to open a new window
        self.root.config(width=500, height=270)
        self.root.title("Control Escolar")

        self.button_frame = tk.Frame(self.root)
        self.button_frame.place(y=230)
        
        # Label and Entry widgets
        lbId = tk.Label(self.root, text="ID:")
        lbId.place(x=10, y=10)

        self.txId = tk.Entry(self.root)
        self.txId.place(x=10, y=30)
        self.txId.config(state="disabled")

        lbNombre = tk.Label(self.root,text="Asignatura")
        lbNombre.place(x=10,y=50) 
        self.txNombre=tk.Entry(self.root, width=30)
        self.txNombre.place(x=10,y=70)
        self.txNombre.config(state="disabled")

        lbCreditos = tk.Label(self.root, text="Creditos")
        lbCreditos.place(x=10,y=90)
        self.txCreditos=tk.Entry(self.root, width=30)
        self.txCreditos.place(x=10,y=110)
        self.txCreditos.config(state="disabled")

        lbCarrera = tk.Label(self.root,text="Carrera")
        lbCarrera.place(x=10,y=130)
        self.cbCarrera=ttk.Combobox(self.root)
        self.cbCarrera.place(x=10,y=150)
        self.cbCarrera.config(state="disabled")
        self.cbCarrera.bind("<<ComboboxSelected>>", self.update_semestres)

        lbSemestre = tk.Label(self.root, text="Semestre")
        lbSemestre.place(x=10,y=170)
        self.cbSemestre=ttk.Combobox(self.root)
        self.cbSemestre.place(x=10,y=190)
        self.cbSemestre.config(state="disabled")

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

    def getNombre(self):
        return self.txNombre.get()

    def setNombre(self, value):
        self.txNombre.delete(0, END)
        self.txNombre.insert(0, value)

    def getSemestre(self):
        return self.cbSemestre.get()

    def setSemestre(self, value):
        self.cbSemestre.set(value)

    def getCreditos(self):
        return self.txCreditos.get()

    def setCreditos(self, value):
        self.txCreditos.delete(0, END)
        self.txCreditos.insert(0, value)

    def getCarrera(self):
        return self.cbCarrera.get()

    def setCarrera(self, value):
        self.cbCarrera.set(value)
        
    def call_to_save(self):
        if not self.txNombre.get() or not self.cbSemestre.get() or not self.txCreditos.get() or not self.cbCarrera.get():
            print("ERROR")
            return
        i = self.cbCarrera.current()
        carrera_id = self.carreras_ids[i]
        if self.typ == 1:
            self.dbmaterias_instance.save(self, carrera_id)
        elif self.typ == 2:
            self.dbmaterias_instance.edit(self, carrera_id)
        self.cancel()

    def call_to_delete(self):
        self.dbmaterias_instance.remove(self)
        self.cancel()

    def call_to_update(self):
        self.typ = 2
        self.txNombre.config(state="normal")
        self.cbCarrera.config(state="readonly")
        self.txCreditos.config(state="normal")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_carreras()

    def call_to_search(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.dbmaterias_instance.search(self)
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnEditar.config(state="normal")
        self.btnEliminar.config(state="normal")
        
    def deshabilitar_botones(self):
        self.btnCancel.config(state="disabled")
        self.btnEditar.config(state="disabled")
        self.btnNuevo.config(state="disabled")
        self.btnSalvar.config(state="disabled")
        self.btnEliminar.config(state="disabled")

    def deshabilitar_entradas(self):
        self.cbSemestre.config(state="disabled")
        self.txNombre.config(state="disabled")
        self.txCreditos.config(state="disabled")
        self.cbCarrera.config(state="disabled")

    def habilitar_entradas(self):
        self.cbSemestre.config(state="readonly")
        self.txNombre.config(state="normal")
        self.txCreditos.config(state="normal")
        self.cbCarrera.config(state="readonly")

    def update_id(self):
        self.txId.config(state="normal")
        self.setId(self.dbmaterias_instance.getMaxId())
        self.txId.config(state="disabled")

    def update_carreras(self):
        query = self.dbmaterias_instance.getCarreras()
        self.carreras_ids = [x[0] for x in query]
        self.carreras_nombres = [x[1] for x in query]
        self.carreras_semestres = [x[2] for x in query]
        self.cbCarrera.config(values=self.carreras_nombres)

    def update_semestres(self, event):
        self.cbSemestre.config(state="readonly")
        i = self.cbCarrera.current()
        ultimo_semestre = self.carreras_semestres[i]
        semestres = []
        for x in range(1, ultimo_semestre + 1):
            semestres.append(x)
        self.cbSemestre.config(values=semestres)

    def nuevo(self):
        self.typ = 1
        self.deshabilitar_botones()
        self.habilitar_entradas()
        self.cbSemestre.config(state="disabled")
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_id()
        self.update_carreras()

    def cancel(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.limpiar()
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnNuevo.config(state="normal")

    def limpiar(self):
        self.txId.delete(0, END)
        self.txNombre.delete(0, END)
        self.txCreditos.delete(0, END)
        self.cbSemestre.set('')
        self.cbCarrera.set("")
        
        
    


