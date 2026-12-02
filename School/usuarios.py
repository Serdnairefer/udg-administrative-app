import tkinter as tk
from tkinter import END,messagebox,ttk


class Usuarios:
    typ = 0
    def __init__(self, dbu):
        self.dbu_instance = dbu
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

        lbNombre = tk.Label(self.root,text="Nombre")
        lbNombre.place(x=10,y=50) 
        self.txNombre=tk.Entry(self.root, width=30)
        self.txNombre.place(x=10,y=70)
        self.txNombre.config(state="disabled")

        lbUsuario = tk.Label(self.root,text="Usuario")
        lbUsuario.place(x=10,y=90)
        self.txUsuario=tk.Entry(self.root, width=20)
        self.txUsuario.place(x=10,y=110)
        self.txUsuario.config(state="disabled")

        lbCorreo = tk.Label(self.root,text="Correo")
        lbCorreo.place(x=150,y=90)
        self.txCorreo=tk.Entry(self.root, width=20)
        self.txCorreo.place(x=150,y=110)
        self.txCorreo.config(state="disabled")

        lbContraseña = tk.Label(self.root,text="Contraseña")
        lbContraseña.place(x=10,y=130)
        self.txContraseña=tk.Entry(self.root, width=30)
        self.txContraseña.place(x=10,y=150)
        self.txContraseña.config(state="disabled")

        lbPerfil = tk.Label(self.root,text="Perfil:")
        lbPerfil.place(x=10,y=170)
        self.cbPerfil=ttk.Combobox(self.root,state="normal",
                                    values=["Admin","Maestro","Alumno"])
        self.cbPerfil.place(x=10,y=190)
        self.cbPerfil.config(state="disabled", width=10)

        lbStatus = tk.Label(self.root,text="Status:")
        lbStatus.place(x=100,y=170)
        self.cbStatus=ttk.Combobox(self.root,state="normal",
                                    values=["Inactivo","Activo"])
        self.cbStatus.place(x=100,y=190)
        self.cbStatus.config(state="disabled")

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

    def getContraseña(self):
        return self.txContraseña.get()

    def setContraseña(self, value):
        self.txContraseña.delete(0, END)
        self.txContraseña.insert(0, value)

    def getCorreo(self):
        return self.txCorreo.get()

    def setCorreo(self, value):
        self.txCorreo.delete(0, END)
        self.txCorreo.insert(0, value)

    def getUsuario(self):
        return self.txUsuario.get()

    def setUsuario(self, value):
        self.txUsuario.delete(0, END)
        self.txUsuario.insert(0, value)

    def getPerfil(self):
        return self.cbPerfil.get()

    def setPerfil(self, value):
        self.cbPerfil.set(value)
        
    def call_to_save(self):
        if not self.txNombre.get() or not self.txContraseña.get() or not self.txUsuario.get() or not self.cbPerfil.get() or not self.txCorreo.get():
            print("ERROR")
            return
        if self.typ == 1:
            self.dbu_instance.save(self)
        elif self.typ == 2:
            self.dbu_instance.edit(self)
        self.cancel()

    def call_to_delete(self):
        self.dbu_instance.remove(self)
        self.cancel()

    def call_to_update(self):
        self.typ = 2
        self.txNombre.config(state="normal")
        self.txUsuario.config(state="normal")
        self.txCorreo.config(state="normal")
        self.cbStatus.config(state="readonly")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnSalvar.config(state="normal")

    def call_to_search(self):
        self.habilitar_entradas()
        self.txId.config(state="normal")
        self.dbu_instance.search(self)
        self.deshabilitar_entradas()
        self.txId.config(state="disabled")
        self.deshabilitar_botones()
        self.btnCancel.config(state="normal")
        self.btnEditar.config(state="normal")
        
    def deshabilitar_botones(self):
        self.btnCancel.config(state="disabled")
        self.btnEditar.config(state="disabled")
        self.btnNuevo.config(state="disabled")
        self.btnSalvar.config(state="disabled")

    def deshabilitar_entradas(self):
        self.txContraseña.config(state="disabled")
        self.txNombre.config(state="disabled")
        self.txUsuario.config(state="disabled")
        self.cbPerfil.config(state="disabled")
        self.txCorreo.config(state="disabled")
        self.cbStatus.config(state="disabled")

    def habilitar_entradas(self):
        self.txCorreo.config(state="normal")
        self.txContraseña.config(state="normal")
        self.txNombre.config(state="normal")
        self.txUsuario.config(state="normal")
        self.cbPerfil.config(state="readonly")
        self.cbStatus.config(state="readonly")

    def update_id(self):
        self.txId.config(state="normal")
        self.setId(self.dbu_instance.getMaxId())
        self.txId.config(state="disabled")

    def nuevo(self):
        self.typ = 1
        self.deshabilitar_botones()
        self.habilitar_entradas()
        self.cbPerfil.current(0)
        self.cbStatus.current(1)
        self.cbStatus.configure(state="disabled")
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
        self.txNombre.delete(0, END)
        self.txUsuario.delete(0, END)
        self.txContraseña.delete(0, END)
        self.txCorreo.delete(0, END)
        self.cbPerfil.set("")
        self.cbStatus.set("")