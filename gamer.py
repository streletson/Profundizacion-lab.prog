import mysql.connector

nombre = input("Ingresa tu nombre: ")
juego = input("Ingresa tu juego favorito: ")
genero = input("Ingresa tu género preferido: ")

#Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="gamers"
)

cursor = conexion.cursor()

#Inserta datos en la tabla de la base de datos
sql = "INSERT INTO perfiles_gamer (nombre, juego_fav, genero_fav) VALUES (%s, %s, %s)"
datos = (nombre, juego, genero)

cursor.execute(sql, datos)
conexion.commit()

print("\nDatos guardados correctamente.\n")

#Muestra los registros
cursor.execute("SELECT * FROM perfiles_gamers")
registros = cursor.fetchall()

print("=== LISTA DE REGISTROS ===")
for fila in registros:
    print(fila)

#cierra conexión
cursor.close()
conexion.close()
