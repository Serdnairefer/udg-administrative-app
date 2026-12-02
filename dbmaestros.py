import conexion as con
import maestros as maestros

class dbMaestros:
    def __init__(self, id) -> None:
        self.uwindow = maestros.Maestros(self, id)
    
    def save(self, maestro, mid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql="insert into maestros_materias(maestro_id, materia_id) values(%s, %s)"
        self.cursor.execute(self.sql, (maestro, mid))
        self.conn.commit()
        self.conn.close()

    def search(self, maestro, id):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor1=self.conn.cursor()
            if id != 0:
                mid = id
            else:
                mid = maestro.getId_s()
            self.sql = "select * from maestros where id=%s"
            self.cursor1.execute(self.sql, (mid, ))
            row = self.cursor1.fetchone()
            self.sql = "select nombre, correo from usuarios where id={} and status = 1".format(row[0])
            self.cursor1.execute(self.sql)
            row2 = self.cursor1.fetchone()
            self.sql = "select nombre from carreras where id={}".format(row[2])
            self.cursor1.execute(self.sql)
            row3 = self.cursor1.fetchone()
            maestro.setId(row[0])
            maestro.setCorreo(row2[1])
            maestro.cbEstudios.current(row[1])
            maestro.setNombre(row2[0])
            try:
                maestro.setCarrera(row3[0])
            except:
                maestro.setCarrera('')
            self.conn.commit()
            self.conn.close()
            return (True, row[2])
        except:
            print("ERROR")
            return (False,)
    
    def edit(self, maestro, carrera_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        id = maestro.getId()
        self.sql = "update maestros set estudios=%s, carrera_id=%s where id={}".format(id)
        self.datos=( maestro.cbEstudios.current(), carrera_id)
        self.cursor1.execute(self.sql, self.datos)
        self.sql = "update usuarios set nombre=%s, correo=%s where id={}".format(id)
        self.datos=(maestro.getNombre(), maestro.getCorreo())
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, maestro):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "update usuarios set status=0 where id={}".format(maestro.getId())
        self.cursor.execute(self.sql)
        self.conn.commit()
        self.conn.close()
        return True

    def remove_materia_maestro(self, materia, maestro):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "delete from maestros_materias where maestro_id=%s and materia_id = %s"
        self.cursor.execute(self.sql, (maestro, materia))
        self.conn.commit()
        self.conn.close()

    def domino(self, mid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "delete from maestros_materias where maestro_id={}".format(mid)
        self.cursor.execute(self.sql)
        self.sql = "update grupos set maestro_id = 0 where maestro_id={}".format(mid)
        self.cursor.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from maestros"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        row = int(row[0])
        self.conn.commit()
        self.conn.close()
        if not row or row == 0:
            return 1
        else:
            return row + 1
        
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
    
    def getItinerario(self, mid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select materia_id from maestros_materias where maestro_id = {}".format(mid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        self.conn.commit()
        self.conn.close()
        if len(row) < 1:
            return False
        else:
            return row
        
    def getItinerario_duplicates(self, materia, mid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select materia_id from maestros_materias where maestro_id = {}".format(mid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        for i in row:
            if i[0] == materia:
                print("MATERIA YA REGISTRADA")
                return False
        self.conn.commit()
        self.conn.close()
        return True
        
    def getMaterias_itinerario(self, mid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select nombre from materias where id = {}".format(mid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
        self.conn.commit()
        self.conn.close()
        return row
    
    def getMaterias_oferta(self, cid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select id, nombre from materias where carrera_id = {}".format(cid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        self.conn.commit()
        self.conn.close()
        return row