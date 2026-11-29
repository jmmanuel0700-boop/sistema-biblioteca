import json
cantidad_de_libros = {"1":"tolstoi resurreccion",
                      "2": "la insoportable levedad del ser",
                      "3":"feminismo no es sexismo",
                      "4": "feminismo es para todo el mundo - bell hooks",
                      "5": "logica de la investigacion cientifica - karl popper",
                      "6":"la nausea - jean paul sartre",
                      "7": "el ser y la nada - jean paul sartre",
                      "8": "la banalidad del mal - hanna arendt",
                      "9": "la condicion humana - hanna arendt",
                      "10": "el extrangero - albert camus"}
usuario = ""
try:
    with open("mis_libros.json", "r")as archivo:
        libros = json.load(archivo)
except FileNotFoundError:
    libros = []
Contador = len(libros)
bloqueado = False
opcion = ""
while opcion != "4":
    print("1. Pedir libros")
    print("2. Ver mis libros")
    print("3. Reportar / Devolver libros")
    print("4. Salir")
    opcion = input("elige una opcion: ")
    if opcion == "1":
         if bloqueado == True:
            print("estas bloqueado, no puedes pedir libros")
         else:
            usuario ="usuario"
            while Contador < 3 and usuario != "0":
                    print(cantidad_de_libros)
                    usuario = input("registre libro ")
                    if usuario != "0":
                        try:
                           elegido = cantidad_de_libros[usuario]
                           libros.append(elegido)
                           with open("mis_libros.json", "w") as archivo:
                              json.dump(libros, archivo)
                           Contador = Contador + 1
                           print(libros)
                           print("el usuario lleva", libros, "reportar en 15 dias")
                        except KeyError:
                           print("ese libro no existe, elije un numero del 1 al 10")
    elif opcion == "2":
             print(libros)
    elif opcion == "3":
      try:
         dias =  int(input("cuantos dias han pasado"))
         if dias > 15:
            bloqueado = True
            print("el usuario ha sido bloqueado")
         else: 
            decision = input("desea renovar o devolver?")
            if decision == "renovar":
                print("tienes 15 dias mas")
            elif decision == "devolver":
                  libros.clear()
                  with open("mis_libros.json", "w") as archivo:   
                     json.dump(libros, archivo)                  
                  Contador = 0
                  print("no debes nada!") 
      except ValueError:
         print("error, escribe SOLO numero NO letras") 