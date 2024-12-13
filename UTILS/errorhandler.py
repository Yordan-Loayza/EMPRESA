import pymysql
import logging
import os


class ErrorHandler:
    @staticmethod
    def setup_logging():

        if not os.path.exists('logs'):
            os.makedirs('logs')

    # Configurar logging
        logging.basicConfig(
            filename='logs/app_errors.log',
            level=logging.ERROR,  # Solo guardar errores
            format='%(asctime)s - %(levelname)s - %(message)s'
        )

    @staticmethod
    def manejar_error(e, con=None):
        """Maneja las excepciones relacionadas con la base de datos y otros errores generales."""

        # Manejo de errores de MySQL
        if isinstance(e, pymysql.MySQLError):
            print(f"Error en MySQL: {e}")
            logging.error(f"Error en MySQL: {e}")
        elif isinstance(e, pymysql.IntegrityError):
            print(f"Error de integridad de datos: {e}")
            logging.error(f"Error de integridad de datos: {e}")
        elif isinstance(e, pymysql.OperationalError):
            print(f"Error operacional de MySQL: {e}")
            logging.error(f"Error operacional de MySQL: {e}")
        elif isinstance(e, pymysql.InterfaceError):
            print(f"Error de interfaz de conexión con MySQL: {e}")
            logging.error(f"Error de interfaz de conexión con MySQL: {e}")
        elif isinstance(e, pymysql.DataError):
            print(f"Error de tipo de datos en la consulta: {e}")
            logging.error(f"Error de tipo de datos en la consulta: {e}")
        elif isinstance(e, pymysql.ProgrammingError):
            print(f"Error de programación (sintaxis) en la consulta: {e}")
            logging.error(
                f"Error de programación (sintaxis) en la consulta: {e}")
        elif isinstance(e, pymysql.DatabaseError):
            print(f"Error general en la base de datos: {e}")
            logging.error(f"Error general en la base de datos: {e}")
        elif isinstance(e, pymysql.InternalError):
            print(f"Error interno en la base de datos: {e}")
            logging.error(f"Error interno en la base de datos: {e}")
        elif isinstance(e, pymysql.NotSupportedError):
            print(f"Funcionalidad no soportada: {e}")
            logging.error(f"Funcionalidad no soportada: {e}")
        elif isinstance(e, pymysql.Warning):
            print(f"Advertencia de MySQL: {e}")
            logging.warning(f"Advertencia de MySQL: {e}")

        # Manejo de errores de tipo Python
        elif isinstance(e, ValueError):
            print(f"Error de valor: {e}")
            logging.error(f"Error de valor: {e}")
        elif isinstance(e, TypeError):
            print(f"Error de tipo: {e}")
            logging.error(f"Error de tipo: {e}")
        elif isinstance(e, ZeroDivisionError):
            print(f"Error: División por cero.")
            logging.error(f"Error: División por cero.")
        elif isinstance(e, FileNotFoundError):
            print(f"Archivo no encontrado: {e}")
            logging.error(f"Archivo no encontrado: {e}")
        elif isinstance(e, IOError):
            print(f"Error de entrada/salida: {e}")
            logging.error(f"Error de entrada/salida: {e}")

        # Errores relacionados con la red y tiempo de espera
        elif isinstance(e, TimeoutError):
            print(f"Error de tiempo de espera: {e}")
            logging.error(f"Error de tiempo de espera: {e}")

        # Excepciones generales
        elif isinstance(e, Exception):
            print(f"Error inesperado: {e}")
            logging.error(f"Error inesperado: {e}")

        # Si se pasó una conexión, realiza el rollback en caso de error
        if con:
            try:
                con.rollback()
                print("Rollback realizado debido al error.")
                logging.error(f"Rollback realizado debido al error: {e}")
            except Exception as rollback_error:
                print(f"Error al realizar rollback: {rollback_error}")
                logging.error(f"Error al realizar rollback: {rollback_error}")
