import sys
from pathlib import Path

# Add the parent directory (project/) to Python's search path
root_dir = Path(__file__).resolve().parent.parent
print(root_dir)
sys.path.append(str(root_dir))


import tkinter as tk
from tkinter import ttk
from src import conexion as con
from PIL import ImageTk, Image
import database.dbcon.dbusuarios as dbusuarios
import database.dbcon.dbmaterias as dbmaterias
import database.dbcon.dbhorarios as dbhorarios
import database.dbcon.dbcarreras as dbcarreras
import database.dbcon.dbaulas as dbaulas
import database.dbcon.dbalumnos as dbalumnos
import database.dbcon.dbmaestros as dbmaestros
import database.dbcon.dbgrupos as dbgrupos
import database.dbcon.dbplaneacion as dbplaneacion

def access():
    user = txUser.get()
    passw = txPass.get()
    con1 = con.conexion()
    conn = con1.open()
    cursor1=conn.cursor()
    sql="SELECT * FROM usuarios WHERE usuario = %s AND contraseña = %s"
    datos=(user, passw)
    cursor1.execute(sql, datos)
    row = cursor1.fetchone()
    if not row:
        print("ERROR")
        return
    id = row[0]
    rol = row[2]
    conn.commit()
    conn.close()
    lbUser.destroy()
    txUser.destroy()
    lbPass.destroy()
    txPass.destroy()
    btnEnter.destroy()
    tk.Label(root, text=f"UDG ID: {user}").pack(pady=5)
    lbRol = tk.Label(root, text=f"Rol: {rol}")
    lbRol.pack(pady=5)
    if rol == "Admin":
        btnUsers=tk.Button(root, text="Usuarios",command=usuarios, width=10, height=1)
        btnUsers.pack(pady=5)
        btnCustm=tk.Button(root,text="Alumnos",command=alumnos, width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Maestros",command=maestros, width=10, height=1)
        btnCustm.pack(pady=5)
        btnCars=tk.Button(root,text="Materias",command=materias, width=10, height=1)
        btnCars.pack(pady=5)
        btnCustm=tk.Button(root,text="Grupos",command=grupos, width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Horarios",command=horarios, width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Salones",command=aulas, width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Carreras",command=carreras, width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Planeacion",command=planeacion, width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Salir",command=root.destroy, width=10, height=1)
        btnCustm.pack(pady=5)
    elif rol == "Alumno":
        btnCustm=tk.Button(root,text="Alumnos",command=lambda: alumnos(id), width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Salir",command=root.destroy, width=10, height=1)
        btnCustm.pack(pady=5)
    elif rol == "Maestro":
        btnCustm=tk.Button(root,text="Maestros",command=lambda: maestros(id), width=10, height=1)
        btnCustm.pack(pady=5)
        btnCustm=tk.Button(root,text="Salir",command=root.destroy, width=10, height=1)
        btnCustm.pack(pady=5)

def usuarios():
    dbusuarios.dbUsuario()

def alumnos(id=0):
    dbalumnos.dbAlumno(id)

def maestros(id=0):
    dbmaestros.dbMaestros(id)

def materias():
    dbmaterias.dbMaterias()

def horarios():
    dbhorarios.dbHorarios()

def carreras():
    dbcarreras.dbCarreras()

def aulas():
    dbaulas.dbAulas()

def grupos():
    dbgrupos.dbGrupo()

def planeacion():
    dbplaneacion.dbPlaneacion()

root=tk.Tk()
root.title("Control Escolar")

image_frame = tk.Frame(root)
image_frame.pack(side=tk.RIGHT, padx=10)

image = (Image.open('docs/cuceis.png'))
resized = image.resize((500,200))
new_image = ImageTk.PhotoImage(resized)

lbImage = tk.Label(image_frame, image=new_image)
lbImage.pack()

lbUser = tk.Label(root, text="UDG ID:")
lbUser.pack(pady=5)
txUser = tk.Entry(root, width=10)
txUser.pack(pady=5)
lbPass = tk.Label(root, text="Contraseña:")
lbPass.pack(pady=5)
txPass = tk.Entry(root, show='*',width=10)
txPass.pack(pady=5)
btnEnter=tk.Button(root,text="Ingresar",command=lambda:access(), width=10, height=1)
btnEnter.pack(pady=5)
root.mainloop()

