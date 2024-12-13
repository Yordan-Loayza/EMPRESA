import pymysql
from UTILS.errorhandler import ErrorHandler

class Conexion:
    def __init__(self, host, user, password, db):
        try:

            self.db = pymysql.connect(
                host=host,
                user=user,
                password=password,
                db=db)
            self.cursor = self.db.cursor()
            # print("Conexión exitosa a la base de datos")

        except Exception as e:
            ErrorHandler.manejar_error(e)
            raise

    def ejecuta_query(self, sql):
        try:
            self.cursor.execute(sql)
            return self.cursor

        except Exception as e:
            ErrorHandler.manejar_error(e)
            self.db.rollback()
            raise

    def desconectar(self):
        try:
            self.db.close()
            # print("Desconexión exitosa de la base de datos.")
        
        except Exception as e:
            ErrorHandler.manejar_error(e)
            raise

    def commit(self):
        try:
            self.db.commit()
            # print("Commit realizado correctamente.")

        except Exception as e:
            ErrorHandler.manejar_error(e)
            self.db.rollback()  
            raise  


    def rollback(self):
        try:
            self.db.rollback()
            # print("Rollback realizado correctamente.")
            
        except Exception as e:
            ErrorHandler.manejar_error(e)
            raise  