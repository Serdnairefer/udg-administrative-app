import conexion as con
import materias as materias

class dbMaterias:
    def __init__(self) -> None:
        self.uwindow = materias.Materias(self)

    def save(self, materia, carrera_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql="insert into materias(nombre, creditos, semestre, carrera_id) values(%s, %s, %s, %s)"
        self.datos=( materia.getNombre(),
                     materia.getCreditos(),
                     materia.getSemestre(),
                     carrera_id)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def search(self, materia):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor1=self.conn.cursor()
            self.sql = "select * from materias where id={}".format(materia.getId_s())
            self.cursor1.execute(self.sql)
            row = self.cursor1.fetchone()
            self.sql = "select nombre from carreras where id={}".format(row[4])
            self.cursor1.execute(self.sql)
            row2 = self.cursor1.fetchone()
            materia.setId(row[0])
            materia.setNombre(row[1])
            materia.setCreditos(row[2])
            materia.setSemestre(row[3])
            materia.setCarrera(row2[0])
            self.conn.commit()
            self.conn.close()
        except:
            print("ERROR")
    
    def edit(self, materia, carrera_id):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor1=self.conn.cursor()
            self.sql = "update materias set nombre=%s, creditos=%s, semestre=%s, carrera_id=%s where id={}".format(materia.getId())
            self.datos=(materia.getNombre(),
                        materia.getCreditos(),
                        materia.getSemestre(),
                        carrera_id )
            self.cursor1.execute(self.sql, self.datos)
            self.conn.commit()
            self.conn.close()
        except:
            print("error")
    
    def remove(self, materia):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "delete from materias where id={}".format(materia.getId())
        self.cursor1.execute(self.sql)
        self.sql = "update grupos set materia_id = 0 where materia_id={}".format(materia.getId())
        self.cursor1.execute(self.sql)
        self.sql = "delete from maestros_materias where materia_id={}".format(materia.getId())
        self.cursor1.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from materias"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        self.conn.commit()
        self.conn.close()
        if not row[0]:
            return 1
        else:
            return row[0] + 1
        
    def getCarreras(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select * from carreras"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row