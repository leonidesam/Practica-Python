import sqlite3
import time

conexion = sqlite3.connect(r"C:\Users\Leo\Desktop\Programas faciles\SQLserver.sql")
cursor = conexion.cursor()

def dia_de_hoy():
    return time.strftime("%Y-%m-%d", time.localtime())

def tipo_de_idioma():
    return input("¿Que idioma utilizaste? ")

def minutos():
    while True:
       minutos = input("Ingresa los minutos estudiados ")
       try:
         return int(minutos)
       except ValueError:
         print(f"{minutos} no es un numero valido. Ingresa un numero")

def si_o_no(texto,devolver_booleano = False):
    while True:
        respuesta = input(f"{texto} (sí/no)").strip().lower()
        if respuesta in ("si","sí","s"):
          return True if devolver_booleano else "Sí"
        elif respuesta in ("no","n"):
          return False if devolver_booleano else "No"
        else:
           print("Escribe solo sí/no (puedes usar s/n)")

def insertar_info(dia,idioma,min,si):
    cursor.execute("""INSERT INTO estudio(dia, idioma, minutos, repaso)
                      VALUES(?,?,?,?)""",
                      (dia, idioma, min, si))
    conexion.commit()
    conexion.close()

def suma_de_minutos(dia,idioma,min):
   cursor.execute("""UPDATE estudio 
                     SET minutos = minutos + ?
                     WHERE dia = ?
                     AND idioma = ?""",
                     (min,dia,idioma))
   
def validar_dia (dia,idioma,min):
    cursor.execute("""SELECT id
                      FROM estudio
                      WHERE dia = ?
                      AND idioma = ?""",(dia,idioma))
    valor = cursor.fetchall() 
    if valor:
       suma_de_minutos(dia,idioma,min)
       return False
    else:
       return True
    
def agregar_dia():
    while True:
      dia = dia_de_hoy()
      idioma = tipo_de_idioma()
      minutos_estudiados = minutos()
      si = si_o_no("¿Es repaso?")
      valido = validar_dia(dia,idioma,minutos_estudiados)
      if valido:
         insertar_info(dia,idioma,minutos_estudiados,si)
      if not si_o_no("¿Quieres agregar algo más?",True):
         break

def registro_de_estudio():
   cursor.execute("""SELECT *
                     FROM estudio""")
   for fila in cursor.fetchall():
     print(fila)


def delete_info(es):
    cursor.execute("""DELETE FROM estudio
                   WHERE id = ?""",(es,)) 
    conexion.commit()
    conexion.close()
    
    


"Ideas ****************************************************************************************************************************************************"
"**********************************************************************************************************************************************************"
"**********************************************************************************************************************************************************"


def registro_de_dias ():
    cursor.execute("""SELECT dia 
                   FROM estudio""")


def info_de_estudio():
    cursor.execute("SELECT dia,id FROM estudio")
    for fila in cursor.fetchall():
       print(fila)
    print("2025-07-13" in cursor.fetchall())


agregar_dia()