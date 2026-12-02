import conexion as con
import carreras as carreras

class dbCarreras:
    def __init__(self) -> None:
        self.uwindow = carreras.Carreras(self)

    def save(self, carrera):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql="insert into carreras(nombre, semestres) values(%s, %s)"
        self.datos=( carrera.getNombre(),
                     carrera.getSemestres() )
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def search(self, carrera):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor1=self.conn.cursor()
            self.sql = "select * from carreras where id={}".format(carrera.getId_s())
            self.cursor1.execute(self.sql)
            row = self.cursor1.fetchone()
            self.conn.commit()
            self.conn.close()
            if row[0]:
                carrera.setId(row[0])
                carrera.setNombre(row[1])
                carrera.setSemestres(row[2])
        except:
            print("ERROR")
    
    def edit(self, carrera):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "update carreras set nombre=%s, semestres=%s where id={}".format(carrera.getId())
        self.datos=(carrera.getNombre(),
                     carrera.getSemestres() )
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, carrera):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "delete from carreras where id={}".format(carrera.getId())
        self.cursor1.execute(self.sql)
        self.sql = "update materias set carrera_id = 0 where carrera_id={}".format(carrera.getId())
        self.cursor1.execute(self.sql)
        self.sql = "update grupos set carrera_id = 0 where carrera_id={}".format(carrera.getId())
        self.cursor1.execute(self.sql)
        self.sql = "update alumnos set carrera_id = 0 where carrera_id={}".format(carrera.getId())
        self.cursor1.execute(self.sql)
        self.sql = "update maestros set carrera_id = 0 where carrera_id={}".format(carrera.getId())
        self.cursor1.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from carreras"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        self.conn.commit()
        self.conn.close()
        if not row[0]:
            return 1
        else:
            return row[0] + 1