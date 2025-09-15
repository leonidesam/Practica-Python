
class Mascota:
    def __init__(self,nombre,especie,edad,vacuna,color,peso,dueño,raza):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad 
        self.vacuna = vacuna
        self.color = color
        self.peso = peso
        self.dueño = dueño
        self.raza = raza


    def caracteristicas(self):
        print(f"Nombre: {self.nombre}\nEspecie: {self.especie}\nEdad: {self.edad}\nTu mascota esta vacunada: {self.vacuna}\nEl color de tu mascota es: {self.color}\nEl peso de tu mascota es: {self.peso}\nEl dueño de la mascota es : {self.dueño}\nLa raza de tu mascota es: {self.raza}")
    
    def cumplir_años(self):
        self.edad += 1
        print(f"!Feliz cumpleaños¡ {self.nombre}")
    
    def cambiar_nombre(self):
        while True:
            nuevo_nombre = input("Ingresa el nuevo nombre: ")
            if nuevo_nombre != self.nombre:
              self.nombre = nuevo_nombre
              break
            else:
                print("Ingresa un nombre diferente")
    
    def vacunar_mascota(self):
         if self.vacuna == True :
            print("Tu mascota ya estaba vacunada")
         else:
           self.vacuna = True
           print("Felicidades tu mascota ya esta vacunada")
    
    def cambio_de_especie(self):
        while True:
            especie_nueva = input("Ingresa una nueva especie")
            if especie_nueva != self.especie:
                self.especie = especie_nueva
                break
            else:
                print("Ingresa una especie diferente")

    def edad_animal_a_humana(self):
         diccionario_de_edades= {"perro":lambda x :16*(x)+31,
                                 "gato" : lambda x: 15 + ((x-1)*5),
                                 "zorro": lambda x: x * 5.71,
                                 "conejo": lambda x : x * 8.89}
         while True :
             try:
                 especie = self.especie.lower()
                 if especie in diccionario_de_edades:
                     edad_humana = diccionario_de_edades[especie](self.edad)
                     print(f"La edad en humano es: {edad_humana}")
                     break
                 else:
                     print("Ingresa un especie dentor de perro,gato,zorro o conejo")
                     self.cambio_de_especie()
                     continue
             except ValueError:
                     print("Hubo un error. Ingresa una especie válida")
                     self.cambio_de_especie()
                     continue

def numero_de_la_lista(numero_de_mascotas):
    while True:
      try:
        numero = input("Ingresa el numero de mascota ")
        if "." in numero:
            print("ingresa un numero valido")
            continue
        elif int(numero) > 0 and int(numero) <= numero_de_mascotas:
            return int(numero)
        else:
            print("Ingresa un numero valido ")
      except ValueError:
          print("Ingresa un numero valido")

def numero_de_menu(diccionario_de_acciones):
    while True:
        numero = input("Ingresa un numero de el menu ")
        if numero in diccionario_de_acciones:
            return numero
        else:
          print("Ingresa una opción valida")

def finalizar():
    print("Se finaliza el rograma")
    exit()

def menu():
    print("""Menu:
1 - Ver características de tu mascota
2 - Cambiar el nombre de tu mascota
3 - Cumplir años de tu mascota
4 - Vacunar a la mascota
5 - Cambiar de especie
6 - Transformar edad de animal a humana
0 - Salir del programa
""")

diccionario_de_acciones = {"0":lambda _:finalizar(),
                           "1":lambda mascota: mascota.caracteristicas(),
                           "2":lambda mascota: mascota.cambiar_nombre(),
                           "3":lambda mascota: mascota.cumplir_años(),
                           "4":lambda mascota: mascota.vacunar_mascota(),
                           "5":lambda mascota: mascota.cambio_de_especie(),
                           "6":lambda mascota: mascota.edad_animal_a_humana()}
mis_mascotas = []
mascota_1 = Mascota("Kia","perro",10,True,"rojo",45,"Leonides","Pitbull")
mascota_2 = Mascota("Aguacato","gato",5,False,"naranja",15,"Leonides","Persa")
mis_mascotas.append(mascota_1)
mis_mascotas.append(mascota_2)

while True:
  print(f"Tienes {len(mis_mascotas)} mascotas cual vamos a sacar?")
  for i, mascota in enumerate(mis_mascotas,start=1):     
     print(f"{i}.{mascota.nombre}")
  mascota_a_sacar = (numero_de_la_lista(len(mis_mascotas)))-1
  mascota_sacada = mis_mascotas[mascota_a_sacar]
  menu()
  acción_de_el_diccionario = numero_de_menu(diccionario_de_acciones) 
  diccionario_de_acciones[acción_de_el_diccionario](mascota_sacada if acción_de_el_diccionario != "0" else None)
  





