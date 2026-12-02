import conexion as con
import grupos

class dbGrupo:
    def __init__(self) -> None:
        self.uwindow = grupos.Grupos(self)

    def save(self, grupo, fecha, edificio_id, aula_id, carrera_id, materia_id, maestro_id, horario_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        nombre = grupo.txNombre.get()
        alumnos = grupo.sbAlumnos.get()
        if self.validate_aula(edificio_id, aula_id, horario_id, fecha) or self.validate_maestro(horario_id, fecha, maestro_id) or self.validate_nombre(carrera_id, materia_id, nombre):
            return
        self.sql="insert into grupos(nombre, fecha, edificio_id, aula_id, carrera_id, materia_id, maestro_id, horario_id, oferta, alumnos) values(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        self.datos=( nombre,
                     fecha,
                     edificio_id,
                     aula_id,
                     carrera_id,
                     materia_id,
                     maestro_id,
                     horario_id,
                     alumnos, alumnos)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def validate_aula(self, edi, aula, hora, fecha, id = 0):
        self.sql="select * from grupos where horario_id = %s and edificio_id = %s and aula_id = %s and fecha = %s and id <> %s"
        self.cursor1.execute(self.sql, (hora, edi, aula, fecha, id))
        row = self.cursor1.fetchall()
        if len(row) > 0:
            print("HORARIO OCUPADO")
            return True
        else:
            return False
        
    def validate_maestro(self, hora, fecha, maestro, id = 0):
        self.sql="select * from grupos where horario_id = %s and fecha = %s and maestro_id = %s and id <> %s"
        self.cursor1.execute(self.sql, (hora, fecha, maestro, id))
        row = self.cursor1.fetchall()
        if len(row) > 0:
            print("HORARIO NO DISPONIBLE AL MAESTRO")
            return True
        else:
            return False
        
    def validate_nombre(self, carrera, materia, nombre, id = 0):
        self.sql="select * from grupos where carrera_id = %s and materia_id = %s and nombre = %s and id <> %s"
        self.cursor1.execute(self.sql, (carrera, materia, nombre, id))
        row = self.cursor1.fetchall()
        if len(row) > 0:
            print("SECCION DUPLICADA")
            return True
        else:
            return False

    def search(self, obj):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor1=self.conn.cursor()
            self.sql = "select * from grupos where id={}".format(obj.getId_s())
            self.cursor1.execute(self.sql)
            grupo = self.cursor1.fetchone()
            self.sql = "select nombre from edificios where id={}".format(grupo[3])
            self.cursor1.execute(self.sql)
            edificio = self.cursor1.fetchone()
            self.sql = "select nombre from aulas where id={}".format(grupo[4])
            self.cursor1.execute(self.sql)
            aula = self.cursor1.fetchone()
            self.sql = "select nombre from carreras where id={}".format(grupo[5])
            self.cursor1.execute(self.sql)
            carrera = self.cursor1.fetchone()
            self.sql = "select nombre from materias where id={}".format(grupo[6])
            self.cursor1.execute(self.sql)
            materia = self.cursor1.fetchone()
            self.sql = "select nombre from usuarios where id={}".format(grupo[7])
            self.cursor1.execute(self.sql)
            maestro = self.cursor1.fetchone()
            self.sql = "select horas from horarios where id={}".format(grupo[8])
            self.cursor1.execute(self.sql)
            horario = self.cursor1.fetchone()
            obj.setId(grupo[0])
            obj.setNombre(grupo[1])
            obj.cbFecha.set(grupo[2])
            try:
                obj.cbEdificio.set(edificio[0])
            except:
                print("EDIFICIO INEXISTENTE")
                obj.cbEdificio.set('')
            try:
                obj.cbAula.set(aula[0])
            except:
                print("AULA INEXISTENTE")
                obj.cbAula.set('')
            try:
                obj.cbCarrera.set(carrera[0])
            except:
                obj.cbCarrera.set('')
                print('CARRERA INEXISTENTE')
            try:
                obj.cbMateria.set(materia[0])
            except:
                obj.cbMateria.set('')
                print('MATERIA INEXISTENTE')
            try:    
                obj.cbMaestro.set(maestro[0])
            except:
                obj.cbMaestro.set('')
                print('MAESTRO INEXISTENTE')
            try:
                obj.cbHorario.set(horario[0])
            except:
                obj.cbHorario.set('')
                print('HORARIO INEXISTENTE')
            obj.setAlumnos(grupo[9])
            self.conn.commit()
            self.conn.close()
            return True
        except:
            print("ERROR EN BUSQUEDA")
            return False
    
    def edit(self, grupo, fecha, edificio_id, aula_id, carrera_id, materia_id, maestro_id, horario_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        id = grupo.getId()
        nombre = grupo.txNombre.get()
        alumnos = grupo.sbAlumnos.get()
        if self.validate_aula(edificio_id, aula_id, horario_id, fecha, id) or self.validate_maestro(horario_id, fecha, maestro_id, id) or self.validate_nombre(carrera_id, materia_id, nombre, id):
            return
        self.sql = "update grupos set nombre=%s, fecha=%s, edificio_id = %s, aula_id = %s, carrera_id = %s, materia_id = %s, maestro_id = %s, horario_id = %s, oferta = %s, alumnos = %s where id={}".format(id)
        self.datos=(nombre, fecha, edificio_id, aula_id, carrera_id, materia_id, maestro_id, horario_id, alumnos, alumnos)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, grupo):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "delete from grupos where id={}".format(grupo.getId())
        self.cursor1.execute(self.sql)
        self.sql = "delete from alumnos_grupos where grupo_id={}".format(grupo.getId())
        self.cursor1.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from grupos"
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
    
    def getMaestros(self, mid):
        maestros = []
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select maestro_id from maestros_materias where materia_id = {}".format(mid)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        for i in row:
            self.sql = "select nombre from usuarios where id = {}".format(i[0])
            self.cursor1.execute(self.sql)
            row_2 = self.cursor1.fetchone()
            maestros.append((i[0], row_2[0]))
        self.conn.commit()
        self.conn.close()
        return maestros
    
    def getHorarios(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select id, horas from horarios"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row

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
    
    def getAulas(self, e_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select * from aulas where edificio_id = {}".format(e_id)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row
    
    def getMaterias(self, c_id):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select id, nombre from materias where carrera_id = {}".format(c_id)
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchall()
        self.conn.commit()
        self.conn.close()
        return row