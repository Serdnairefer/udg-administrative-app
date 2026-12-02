import src.conexion as con
import src.usuarios as users

class dbUsuario:
    def __init__(self) -> None:
        self.uwindow = users.Usuarios(self)

    def save(self, user):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        usuario = user.getUsuario()
        perfil = user.getPerfil()
        if not self.validate(usuario):
            print("USUARIO YA REGISTRADO")
            return
        self.sql="insert into usuarios(nombre, usuario, correo, contraseña, rol, status) values(%s, %s, %s, %s, %s, %s)"
        self.datos=( user.getNombre(),
                     usuario,
                     user.getCorreo(),
                     user.getContraseña(),
                     perfil, 1)
        self.cursor1.execute(self.sql, self.datos)
        if perfil == "Alumno":
            self.sql="insert into alumnos(id, status) values(%s, %s)"
            self.datos=(user.getId(), True)
            self.cursor1.execute(self.sql, self.datos)
        elif perfil == "Maestro":
            self.sql="insert into maestros(id, status) values(%s, %s)"
            self.datos=(user.getId(), True)
            self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def validate(self, user, id = 0):
        self.sql = "select * from usuarios where id <> %s and usuario=%s"
        self.cursor1.execute(self.sql, (id, user))
        row = self.cursor1.fetchall()
        if len(row) > 0:
            return False
        else:
            return True

    def search(self, user):
        try:
            self.con=con.conexion()
            self.conn=self.con.open()
            self.cursor1=self.conn.cursor()
            self.sql = "select * from usuarios where id={}".format(user.getId_s())
            self.cursor1.execute(self.sql)
            row = self.cursor1.fetchone()
            self.conn.commit()
            self.conn.close()
            if row[0]:
                user.setId(row[0])
                user.setNombre(row[1])
                user.setUsuario(row[4])
                user.setCorreo(row[3])
                user.setContraseña("*********")
                user.setPerfil(row[2])
                user.cbStatus.current(row[6])
        except:
            print("ERROR")
    
    def edit(self, user):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        perfil = user.getPerfil()
        nombre = user.getNombre()
        usuario = user.getUsuario()
        status = user.cbStatus.current()
        uid = user.getId()
        if not self.validate(usuario, uid):
            print("USUARIO YA REGISTRADO")
            return
        self.sql = "update usuarios set nombre=%s, usuario=%s, correo=%s, rol=%s, status = %s where id={}".format(uid)
        self.datos=( nombre,
                     usuario,
                     user.getCorreo(),
                     perfil, status)
        self.cursor1.execute(self.sql, self.datos)
        self.conn.commit()
        self.conn.close()
    
    def remove(self, user):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor=self.conn.cursor()
        id = user.getId()
        perfil = user.getPerfil()
        self.sql = "delete from usuarios where id={}".format(id)
        self.cursor.execute(self.sql)
        if perfil == "Alumno":
            self.sql="delete from alumnos where id = {}".format(id)
            self.cursor.execute(self.sql)
        elif perfil == "Maestro":
            self.sql="delete from maestros where id = {}".format(id)
            self.cursor.execute(self.sql)
        self.conn.commit()
        self.conn.close()

    def getMaxId(self):
        self.con=con.conexion()
        self.conn=self.con.open()
        self.cursor1=self.conn.cursor()
        self.sql = "select max(id) from usuarios"
        self.cursor1.execute(self.sql)
        row = self.cursor1.fetchone()
        row = int(row[0])
        self.conn.commit()
        self.conn.close()
        if not row or row == 0:
            return 1
        else:
            return row + 1