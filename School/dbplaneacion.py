import conexion as con
import planeacion as pan

class dbPlaneacion:
    def __init__(self) -> None:
        self.uwindow = pan.Planeacion(self)

    def save(self, planeacion, edificio_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        planeacion = planeacion.getplaneacion()
        if not self.validate(planeacion, edificio_id):
            print("DUPLICADO")
            return
        self.sql="insert into planeacion(nombre, edificio_id) values(%s, %s)"
        self.datos=( planeacion,
                     edificio_id)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def search(self, planeacion):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select * from planeacion where id={}".format(planeacion.getId_s())
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        if row:
            planeacion.setId(row[0])
            planeacion.setplaneacion(row[1])
            self.sql = "select nombre from edificios where id={}".format(row[2])
            self.cursor1.execute(self.sql)
            row = self.cursor1.fetchone()
            planeacion.setEdificio(row[0])
            return True
        else:
            print("ERROR")
            return False
    
    def edit(self, planeacion, edificio_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        salon = planeacion.getplaneacion()
        id = planeacion.getID()
        if not self.validate(salon, edificio_id, id):
            print("DUPLICADO")
            return
        self.sql = "update planeacion set nombre=%s, edificio_id=%s where id={}".format(id)
        self.datos=(salon, edificio_id)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, planeacion):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "delete from planeacion where id={}".format(planeacion.getID())
        self.cursor1.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def validate(self, planeacion, edificio, id = 0):
        self.sql = "select * from planeacion where nombre=%s and edificio_id=%s and id <> %s"
        self.cursor1.execute(self.sql, (planeacion, edificio, id))
        row = self.cursor1.fetchall()
        if len(row) > 0:
            return False
        else:
            return True

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from planeacion"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        self.conn.commit()
        self.conn.close()
        if not row[0]:
            return 1
        else:
            return row[0] + 1
        
    def getData(self, eid, aid, mid, hid):
        data = []
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select nombre from edificios where id={}".format(eid)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        self.sql = "select nombre from aulas where id={}".format(aid)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        self.sql = "select nombre from usuarios where id={}".format(mid)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        self.sql = "select horas from horarios where id={}".format(hid)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        self.conn.commit()
        self.conn.close()
        return data
    
    def getCarreras(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select id, nombre from carreras"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row
    
    def getMaterias(self, cid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select id, nombre from materias where carrera_id = {}".format(cid)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row
    
    def getGrupos(self, mid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select * from grupos where materia_id = {}".format(mid)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row