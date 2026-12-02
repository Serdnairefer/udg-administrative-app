import tkinter as tk
from tkinter import END,messagebox,ttk


class Carreras:
    typ = 0
    def __init__(self, dbcarreras):
        self.dbcarreras_instance = dbcarreras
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

        lbNombre = tk.Label(self.root,text="Nombre carrera")
        lbNombre.place(x=10,y=50) 
        self.txNombre=tk.Entry(self.root, width=30)
        self.txNombre.place(x=10,y=70)
        self.txNombre.config(state="disabled")

        lbSemestres = tk.Label(self.root, text="Semestres")
        lbSemestres.place(x=10,y=90)
        self.sbSemestres=tk.Spinbox(self.root, width=5, from_=1, to=9)
        self.sbSemestres.place(x=10,y=110)
        self.sbSemestres.config(state="disabled")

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

    def getSemestres(self):
        return self.sbSemestres.get()

    def setSemestres(self, value):
        self.sbSemestres.delete(0, END)
        self.sbSemestres.insert(0, value)
        
    def call_to_save(self):
        if not self.txNombre.get() or not self.sbSemestres.get() or not self.sbSemestres.get():
            print("ERROR")
            return
        if self.typ == 1:
            self.dbcarreras_instance.save(self)
        elif self.typ == 2:
            self.dbcarreras_instance.edit(self)
        self.cancel()

    def call_to_delete(self):
        self.dbcarreras_instance.remove(self)
        self.cancel()

    def call_to_update(self):
        self.typ = 2
        self.txNombre.config(state="normal")
        self.sbSemestres.config(state="normal")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")

    def call_to_search(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.sbSemestres.config(state="normal")
        self.dbcarreras_instance.search(self)
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnEliminar.config(state="normal")
        self.btnEditar.config(state="normal")
        
    def deshabilitar_botones(self):
        self.btnCancel.config(state="disabled")
        self.btnEditar.config(state="disabled")
        self.btnNuevo.config(state="disabled")
        self.btnSalvar.config(state="disabled")
        self.btnEliminar.config(state="disabled")

    def deshabilitar_entradas(self):
        self.sbSemestres.config(state="disabled")
        self.txNombre.config(state="disabled")

    def habilitar_entradas(self):
        self.sbSemestres.config(state="readonly")
        self.txNombre.config(state="normal")

    def update_id(self):
        self.txId.config(state="normal")
        self.setId(self.dbcarreras_instance.getMaxId())
        self.txId.config(state="disabled")

    def nuevo(self):
        self.typ = 1
        self.deshabilitar_botones()
        self.habilitar_entradas()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_id()

    def cancel(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.sbSemestres.config(state="normal")
        self.limpiar()
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnNuevo.config(state="normal")

    def limpiar(self):
        self.txId.delete(0, END)
        self.txNombre.delete(0, END)
        self.sbSemestres.delete(0, END)
        self.sbSemestres.delete(0, END)
        
        
    


