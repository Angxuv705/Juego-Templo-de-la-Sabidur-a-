#Juego El templo de la inteligencia 
print("El templo de la inteligencia")
print("Eres un aprendiz, en cada sala debes buscar la mejor opcion para recolectar mas sabiduria")
print("Solo existen correcto o incorrecta si te equivocas perderas la opcion de ser del templo")
print ("Ten cuidado en algunas Salas pierdes todo el recorrido y deberas de inicar de 0")
print("Inicia con La entrada Dramatica")
print("Un letrero dice: 'NO ENTRES SIN LEER'")
print("1. Entrar sin leer")
print("2. Leer el letrero")
correctas = 10 
decision1 = int(input("elige la opcion"))
def opcionelegida (correctas):
  if  decision1 == 1:
      correctas -= 2
      print (" sin leer como piensas ser inteligente")
  elif decision1 == 2:
      correctas += 2
      print ("Excelente broki, 2 puntos")
  else:
      correctas -=2
      print ("opcion invalida -2 puntos") 
  return correctas
correctas = opcionelegida(correctas)
print("Puntaje:",correctas)

print ("Seguimos Sala 2")
print ("Aqui hay un guardian para seguir")
print("Tienes que convencerlo de que eres bueno")
print("Te pide hablar")
print ("aparecio un Buho que te da dos opciones segun lo que eligas te ayudara")
print("""
      ,_,  
     (O,O)   Búho observando tus decisiones
     (   ) 
     -"-"----
   /  | |  \
  /   | |   \
      |_| 
     /___\
     """)
print("1.decir la verdad como aprendiz")
print("2. Mentir de que eres un gran cientifico")
decision2 = int(input("elige la opcion"))
def guardian (correctas):
    if decision2  == 1:
       correctas +=2
       print ("Esa era broki")
    elif decision2 == 2:
       correctas -=2
       print("Obvio se dio cuenta")
    else: 
       correctas -= 2
       print ("toco sacar la nacho lee")
    return (correctas)
correctas = guardian(correctas)
print("puntaje actual",correctas)
print("Seguimos Sala 3")
print("Llegas a una sala con una estatua antigua")
print("La estatua te hace una pregunta sencilla")
print("Si respondes sin pensar puede salir mal")
print("1. Responder rapido")
print("2. Pensar antes de responder")
print("""
   [||||]
    (--)
   <|  |>
    |  |
   /____\
El guardian cruza los brazos y te mira
""")

decision3 = int(input("elige la opcion"))

def estatua(correctas):
    if decision3 == 1:
        correctas -= 2
        print("Respondiste muy rapido y te equivocaste")
    elif decision3 == 2:
        correctas += 2
        print("Pensaste bien la estatua te respeta")
    else:
        correctas -= 2
        print("Opcion invalida la estatua se molesta")
    return correctas

correctas = estatua(correctas)
print("puntaje actual", correctas)

print("Seguimos Sala 4")
print("Hay un boton rojo gigante")
print("Un letrero dice NO PRESIONAR")
print("1. Presionar el boton")
print("2. No presionar el boton")

decision4 = int(input("elige la opcion"))

def boton(correctas):
    if decision4 == 1:
        correctas -= 2
        print("Presionaste el boton mala idea")
    elif decision4 == 2:
        correctas += 2
        print("Te controlaste eso es inteligencia")
    else:
        correctas -= 2
        print("Opcion invalida pierdes puntos")
    return correctas

correctas = boton(correctas)
print("puntaje actual", correctas)

print("Sala Final")
print("Un sabio te hace la ultima pregunta")
print("Te pregunta que prefieres")
print("1. La respuesta rapida")
print("2. La respuesta correcta")

decision5 = int(input("elige la opcion"))

def final(correctas):
    if decision5 == 1:
        correctas -= 2
        print("Elegiste rapido y fallaste")
    elif decision5 == 2:
         correctas += 2
         print("Elegiste bien el sabio esta orgulloso")
    else:
         correctas -= 2
         print("Opcion invalida el sabio se va")
    return correctas

correctas = final(correctas)
print("Puntaje final", correctas)
if correctas >= 16:
    print("Lograste entrar al templo eres sabio")
elif correctas >= 10:
    print("Pasaste el templo pero aun puedes mejorar")
else:
    print("No lograste convencer al templo")
    