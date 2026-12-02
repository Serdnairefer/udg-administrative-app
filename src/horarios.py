import tkinter as tk
from tkinter import END,messagebox,ttk


class Horarios:
    typ = 0
    def __init__(self, dbHorarios):
        self.matutino = ["07:00-09:00", "09:00-11:00", "11:00-13:00"]
        self.vespertino = ["13:00-15:00", "15:00-17:00", "17:00-19:00"]
        self.dbHorarios_instance = dbHorarios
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

        lbTurno = tk.Label(self.root,text="Turno:")
        lbTurno.place(x=10,y=50)
        self.cbTurno=ttk.Combobox(self.root, values=["Matutino", "Vespertino"])
        self.cbTurno.place(x=10,y=70)
        self.cbTurno.config(state="disabled")
        self.cbTurno.bind("<<ComboboxSelected>>", self.actualizar_turnos)

        lbHora = tk.Label(self.root, text="Hora")
        lbHora.place(x=10,y=90)
        self.cbHora=ttk.Combobox(self.root)
        self.cbHora.place(x=10,y=110)
        self.cbHora.config(state="disabled")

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

    def getHora(self):
        return self.cbHora.get()

    def setHora(self, value):
        self.cbHora.set(value)

    def getTurno(self):
        return self.cbTurno.get()

    def setTurno(self, value):
        self.cbTurno.set(value)
        
    def actualizar_turnos(self, event):
        self.cbHora.config(state="readonly")
        if self.cbTurno.get() == "Vespertino":
            self.cbHora.config(values=self.vespertino)
        elif self.cbTurno.get() == "Matutino":
            self.cbHora.config(values=self.matutino)

    def call_to_save(self):
        if not self.cbHora.get() or not self.cbTurno.get():
            print("ERROR")
            return
        if self.typ == 1:
            self.dbHorarios_instance.save(self)
        elif self.typ == 2:
            self.dbHorarios_instance.edit(self)
        self.cancel()

    def call_to_delete(self):
        self.dbHorarios_instance.remove(self)
        self.cancel()

    def call_to_update(self):
        self.typ = 2
        self.cbTurno.config(state="readonly")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")

    def call_to_search(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.dbHorarios_instance.search(self)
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
        self.cbHora.config(state="disabled")
        self.cbTurno.config(state="disabled")

    def habilitar_entradas(self):
        self.cbHora.config(state="readonly")
        self.cbTurno.config(state="readonly")

    def update_id(self):
        self.txId.config(state="normal")
        self.setId(self.dbHorarios_instance.getMaxId())
        self.txId.config(state="disabled")

    def nuevo(self):
        self.typ = 1
        self.deshabilitar_botones()
        self.habilitar_entradas()
        self.cbHora.config(state="disabled")
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")
        self.update_id()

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
        self.cbHora.set("")
        self.cbTurno.set("")
        
        
    


