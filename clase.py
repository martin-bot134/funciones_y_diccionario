def solicita_y_valida_numero():
    while True:
         try:
          numero = int(input("ingrese un numero: "))
          break
         except ValueError:
          print("ingrese un numero correcto")
          return numero
         finally:
      

    

          if numero >0:
            print("es oisitivo: ")
          elif numero <0:
           print("es negativo: ")
    else:
     print("es 0: ")
