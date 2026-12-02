import conexion as con
import alumnos as alumnos

class dbAlumno:
    def __init__(self, id) -> None:
        self.uwindow = alumnos.Alumnos(self, id)

    def save(self, alumno, gid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        alumno_id = alumno.getId()
        self.sql="insert into alumnos_grupos(alumno_id, grupo_id) values(%s, %s)"
        self.cursor.execute(self.sql, (alumno_id, gid))
        self.sql = "update grupos set alumnos = alumnos - 1 where id={}".format(gid)
        self.cursor.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def search(self, alumno, id):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor=self.conn.cursor()
            if id != 0:
                aid = id
            else:
                aid = alumno.getId_s()
            self.sql = "select * from alumnos where id={}".format(aid)
            self.cursor.execute(self.sql)
            row = self.cursor.fetchone()
            self.sql = "select nombre, correo from usuarios where id={} and status = 1".format(row[0])
            self.cursor.execute(self.sql)
            row2 = self.cursor.fetchone()
            self.sql = "select nombre from carreras where id={}".format(row[2])
            self.cursor.execute(self.sql)
            row3 = self.cursor.fetchone()
            alumno.setId(row[0])
            alumno.setCorreo(row2[1])
            alumno.setNombre(row2[0])
            try:
                alumno.setCarrera(row3[0])
            except:
                alumno.setCarrera('')
            self.conn.commit()
            self.conn.close()
            return (True, row[2])
        except:
            print("ERROR")
            return (False,)
    
    def edit(self, alumno, carrera_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        id = alumno.getId()
        self.sql = "update alumnos set carrera_id=%s where id={}".format(id)
        self.datos=(carrera_id, )
        self.cursor.execute(self.sql, self.datos)
        self.sql = "update usuarios set nombre=%s, correo=%s where id={}".format(id)
        self.datos=(alumno.getNombre(), alumno.getCorreo())
        self.cursor.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, alumno):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "update usuarios set status=0 where id={}".format(alumno.getId())
        self.cursor.execute(self.sql)
        self.conn.commit()
        self.conn.close()
        return True

    def remove_alumno_grupo(self, grupo, alumno):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "delete from alumnos_grupos where alumno_id=%s and grupo_id = %s"
        self.cursor.execute(self.sql, (alumno, grupo))
        self.sql = "update grupos set alumnos = alumnos + 1 where id={}".format(grupo)
        self.cursor.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def domino(self, aid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select grupo_id from alumnos_grupos where alumno_id={}".format(aid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        for i in row:
            self.sql = "update grupos set alumnos = alumnos + 1 where id={}".format(i[0])
            self.cursor.execute(self.sql)
        self.sql = "delete from alumnos_grupos where alumno_id={}".format(aid)
        self.cursor.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select max(id) from alumnos"
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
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
        self.cursor=self.conn.cursor()
        self.sql = "select * from carreras"
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        self.conn.commit()
        self.conn.close()
        return row
    
    def getGrupos(self, alumno, mid):
        id = alumno.getId()
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select * from grupos where alumnos > 0 and materia_id = {}".format(mid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        counter = 0
        for i in row:
            if self.Validate_duplicates(id, i[0]):
                row.pop(counter)
                counter -= 1
            counter += 1
        self.conn.commit()
        self.conn.close()
        return row
    
    def getCupos(self, gid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select alumnos from grupos where id = {}".format(gid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
        self.conn.commit()
        self.conn.close()
        if row[0] == 0:
            return False
        else:
            return True
    
    def getAlumno_grupos(self, gid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select nombre, fecha, edificio_id, aula_id, materia_id, horario_id, maestro_id from grupos where id = {}".format(gid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
        self.conn.commit()
        self.conn.close()
        return row
    
    def Validate_duplicates(self, aid, gid):
        self.sql = "select * from alumnos_grupos where grupo_id = %s and alumno_id = %s"
        self.cursor.execute(self.sql, (gid, aid))
        row = self.cursor.fetchone()
        if not row:
            return False
        elif len(row) > 0:
            return True

    def getMaterias(self, cid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select * from materias where carrera_id = {}".format(cid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        self.conn.commit()
        self.conn.close()
        return row
    
    def getData(self, eid, aid, hid, mid, materia):
        data = []
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select nombre from edificios where id = {}".format(eid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        self.sql = "select nombre from aulas where id = {}".format(aid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        if materia != 0:
            self.sql = "select nombre from materias where id = {}".format(materia)
            self.cursor.execute(self.sql)
            row = self.cursor.fetchone()
            try:
                data.append(row[0])
            except:
                data.append('')
        self.sql = "select horas from horarios where id = {}".format(hid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        self.sql = "select nombre from usuarios where id = {}".format(mid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchone()
        try:
            data.append(row[0])
        except:
            data.append('')
        self.conn.commit()
        self.conn.close()
        return data
    
    def getItinerario(self, aid):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select grupo_id from alumnos_grupos where alumno_id = {}".format(aid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        self.conn.commit()
        self.conn.close()
        if len(row) < 1:
            print("Alumno sin grupos")
            return False
        else:
            return row
        
    def getItinerario_duplicates(self, aid, horario, materia, fecha):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        self.sql = "select grupo_id from alumnos_grupos where alumno_id = {}".format(aid)
        self.cursor.execute(self.sql)
        row = self.cursor.fetchall()
        for i in row:
            self.sql = "select fecha, materia_id, horario_id from grupos where id = {}".format(i[0])
            self.cursor.execute(self.sql)
            row_2 = self.cursor.fetchone()
            if (row_2[0] == fecha and row_2[2] == horario) or row_2[1] == materia:
                print("HORARIO OCUPADO/MATERIA YA REGISTRADA")
                return False
        self.conn.commit()
        self.conn.close()
        return True
        
        