import pyodbc
import psycopg2
from psycopg2.extras import RealDictCursor
import os

def get_db_connection():
  """
  Establece conexión con la base de datos PostgreSQL
  Returns:
    conn: Conexión a la base de datos
    """
  try:
    # Conexión a PostgreSQL - parámetros coincidentes con docker-compose
    conn = psycopg2.connect(
      host="localhost",
      database="algorithm_playground",
      user="admin",
      password="admin123",
      port=5432,
      cursor_factory=RealDictCursor # Para obtener resultados como diccionarios
    )
    print("Conexión a Postgre establecida correctamente")
    return conn
  except Exception as e:
    print(f"Error al establecer conexión a la base de datos: {e}")
    return None
  
def test_connection():
  """
  Función para probar que la conexión a la base de datos funciona 
  """
  conn = get_db_connection()
  if conn:
    try:
      cursor = conn.cursor()
      cursor.execute("SELECT version();")
      db_version = cursor.fetchone()
      print(f"Versión de PostgreSQL: {db_version['version']}")

      # Verificar que nuestras tablas existen
      cursor.execute("""
                     SELECT table_name
                     FROM information_schema.tables
                     WHERE table_schema = 'public';
                     """)
      tables = cursor.fetchall()
      print("Tablas en la base de datos:")
      for table in tables:
        print(f" - {table['table_name']}")
    
    except Exception as e:
      print(f"Error en test_connection: {e}")
    finally:
      conn.close()
  else:
    print("No se pudo establecer conexión con la base de datos")

# Si se ejecuta este archivo directamente, prueba la conexión
if __name__ == "__main__":
  test_connection()