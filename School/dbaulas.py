import conexion as con
import aulas as aulas

class dbAulas:
    def __init__(self) -> None:
        self.uwindow = aulas.Aulas(self)

    def save(self, aula, edificio_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        aula = aula.getAula()
        if not self.validate(aula, edificio_id):
            print("DUPLICADO")
            return
        self.sql="insert into aulas(nombre, edificio_id) values(%s, %s)"
        self.datos=( aula,
                     edificio_id)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def search(self, aula):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select * from aulas where id={}".format(aula.getId_s())
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        if row:
            aula.setId(row[0])
            aula.setAula(row[1])
            self.sql = "select nombre from edificios where id={}".format(row[2])
            self.cursor1.execute(self.sql)
            row = self.cursor1.fetchone()
            aula.setEdificio(row[0])
            return True
        else:
            print("ERROR")
            return False
    
    def edit(self, aula, edificio_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        salon = aula.getAula()
        id = aula.getID()
        if not self.validate(salon, edificio_id, id):
            print("DUPLICADO")
            return
        self.sql = "update aulas set nombre=%s, edificio_id=%s where id={}".format(id)
        self.datos=(salon, edificio_id)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, aula):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "delete from aulas where id={}".format(aula.getID())
        self.cursor1.execute(self.sql)
        self.sql = "update grupos set aula_id = 0 where aula_id={}".format(aula.getID())
        self.cursor1.execute(self.sql)
        self.conn.commit()
        self.conn.close()
        return True

    def validate(self, aula, edificio, id = 0):
        self.sql = "select * from aulas where nombre=%s and edificio_id=%s and id <> %s"
        self.cursor1.execute(self.sql, (aula, edificio, id))
        row = self.cursor1.fetchall()
        if len(row) > 0:
            return False
        else:
            return True

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from aulas"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        self.conn.commit()
        self.conn.close()
        if not row[0]:
            return 1
        else:
            return row[0] + 1
        
    def getEdificios(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select * from edificios"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row