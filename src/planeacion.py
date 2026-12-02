import tkinter as tk
from tkinter import ttk

class Planeacion:
    def __init__(self, obj):
        self.dbinstancia = obj
        self.root = tk.Toplevel()
        self.root.title("Planeacion")
        self.table = ttk.Treeview(self.root, columns=("col1", "col2", "col3", "col4", "col5", "col6", "col7", "col8"))
        self.table.heading("#0", text="Seccion")
        self.table.heading("col1", text="Fechas")
        self.table.heading("col2", text="Edificio")
        self.table.heading("col3", text="Aula")
        self.table.heading("col4", text="Maestro")
        self.table.heading("col5", text="Horario")
        self.table.heading("col6", text="Cupos")
        self.table.heading("col7", text="Oferta")
        self.table.heading("col8", text="ID")
        
        self.table.column("#0", width=300)
        self.table.column("col1", width=100, anchor="center")
        self.table.column("col2", width=100, anchor="center")
        self.table.column("col3", width=100, anchor="center")
        self.table.column("col4", width=100, anchor="center")
        self.table.column("col5", width=100, anchor="center")
        self.table.column("col6", width=100, anchor="center")
        self.table.column("col7", width=100, anchor="center")
        self.table.column("col8", width=100, anchor="center")
        self.table.pack(side=tk.LEFT, padx=5)

        self.update_planeacion()

    def update_planeacion(self):
        query = self.dbinstancia.getCarreras()
        if not query:
            return
        self.carreras_ids = []
        self.carreras_nombres = []
        for i in query:
            self.carreras_ids.append(i[0])
            self.carreras_nombres.append(i[1])
            carrera = self.table.insert("", "end", text=f"{i[1]}", values=[])
            query_2 = self.dbinstancia.getMaterias(i[0])
            if len(query_2) < 1:
                continue
            self.materias_ids = []
            self.materias_nombres = []  
            for x in query_2:
                self.materias_ids.append(x[0])
                self.materias_nombres.append(x[1])
                materia = self.table.insert(carrera, "end", text=f"{x[1]}", values=[])
                query_3 = self.dbinstancia.getGrupos(x[0])
                if len(query_3) < 1:
                    continue
                self.grupos_edificios = []
                self.grupos_aulas = []
                self.grupos_maestros = []
                self.grupos_horarios = []
                for y in query_3:
                    data = self.dbinstancia.getData(y[3], y[4], y[7], y[8])  
                    data.insert(0, y[2])
                    data.insert(5, y[9])
                    data.insert(6, y[10])
                    data.insert(7, y[0])
                    self.table.insert(materia, "end", text=f"{y[1]}", values=data)
    

    def destroy(self):
        self.root.destroy()

    def delete(self):
        for i in self.table.get_children():
            self.table.delete(i)