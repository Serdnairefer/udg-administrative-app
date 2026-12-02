import conexion as con
import horarios as horas

class dbHorarios:
    def __init__(self) -> None:
        self.uwindow = horas.Horarios(self)

    def save(self, horario):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        if self.validate(horario):    
            self.sql="insert into horarios(turno, horas) values(%s, %s)"
            self.datos=( horario.getTurno(),
                        horario.getHora() )
            self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def search(self, horario):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor1=self.conn.cursor()
            self.sql = "select * from horarios where id={}".format(horario.getId_s())
            self.cursor1.execute(self.sql)
            row = self.cursor1.fetchone()
            self.conn.commit()
            self.conn.close()
            if row[0]:
                horario.setId(row[0])
                horario.setTurno(row[1])
                horario.setHora(row[2])
        except:
            print("ERROR")
    
    def edit(self, horario):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        if self.validate(horario):
            self.sql = "update horarios set turno=%s, horas=%s where id={}".format(horario.getId())
            self.datos=(horario.getTurno(),
                        horario.getHora() )
            self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, horario):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "delete from horarios where id={}".format(horario.getId())
        self.cursor1.execute(self.sql)
        self.sql = "update grupos set horario_id = 0 where horario_id={}".format(horario.getId())
        self.cursor1.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from horarios"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        self.conn.commit()
        self.conn.close()
        row = row[0]
        if not row:
            return 1
        else:
            return row + 1
        
    def validate(self, obj):
        self.sql="select * from horarios where horas = %s and id <> %s"
        self.cursor1.execute(self.sql, (obj.getHora(), obj.getId()))
        row = self.cursor1.fetchall()
        if len(row) > 0:
            print("HORARIO YA REGISTRADO")
            return False
        else:
            return True