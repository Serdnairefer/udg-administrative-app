
import tkinter as tk
from tkinter import END,messagebox,ttk


class Aulas:
    typ = 0
    def __init__(self, dbaulas):
        self.dbaulas_instance = dbaulas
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

        lbAula = tk.Label(self.root,text="Aula")
        lbAula.place(x=10,y=50) 
        self.txAula=tk.Entry(self.root, width=30)
        self.txAula.place(x=10,y=70)
        self.txAula.config(state="disabled")

        lbEdificio = tk.Label(self.root, text="Edificio")
        lbEdificio.place(x=10,y=170)
        self.cbEdificio=ttk.Combobox(self.root)
        self.cbEdificio.place(x=10,y=190)
        self.cbEdificio.config(state="disabled")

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
    
    def getID(self):
        return self.txId.get()
    
    def setId(self, value):
        self.txId.delete(0, END)
        self.txId.insert(0, value)

    def getAula(self):
        return self.txAula.get()

    def setAula(self, value):
        self.txAula.delete(0, END)
        self.txAula.insert(0, value)

    def getEdificio(self):
        return self.cbEdificio.get()

    def setEdificio(self, value):
        self.cbEdificio.set(value)
        
    def call_to_save(self):
        if not self.txAula.get() or not self.cbEdificio.get():
            print("ERROR")
            return
        i = self.cbEdificio.current()
        edificio_id = self.edificios_id[i]
        if self.typ == 1:
            self.dbaulas_instance.save(self, edificio_id)
        elif self.typ == 2:
            self.dbaulas_instance.edit(self, edificio_id)
        self.cancel()

    def call_to_delete(self):
        query = self.dbaulas_instance.remove(self)
        self.cancel()

    def call_to_update(self):
        self.typ = 2
        self.txAula.config(state="normal")
        self.cbEdificio.config(state="readonly")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.btnEliminar.config(state="normal")
        self.update_edificios()

    def call_to_search(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        query = self.dbaulas_instance.search(self)
        if not query:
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
        self.btnNuevo.config(state="disabled")
        self.btnSalvar.config(state="disabled")
        self.btnEliminar.config(state="disabled")

    def deshabilitar_entradas(self):
        self.cbEdificio.config(state="disabled")
        self.txAula.config(state="disabled")

    def habilitar_entradas(self):
        self.cbEdificio.config(state="readonly")
        self.txAula.config(state="normal")

    def update_id(self):
        self.txId.config(state="normal")
        self.setId(self.dbaulas_instance.getMaxId())
        self.txId.config(state="disabled")

    def update_edificios(self):
        query = self.dbaulas_instance.getEdificios()
        self.edificios_id = [x[0] for x in query]
        self.edificios_nombres = [x[1] for x in query]
        self.cbEdificio.config(values=self.edificios_nombres)

    def nuevo(self):
        self.typ = 1
        self.deshabilitar_botones()
        self.habilitar_entradas()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_id()
        self.update_edificios()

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
        self.txAula.delete(0, END)
        self.cbEdificio.set('')
        
        
    


