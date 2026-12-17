print("*****************************")
print("bienvenido a mi calculadora💗")
print("*****************************")


while True:
    print("") 
    print("¿Que operacion deseas realizar")
    print("a. sumar")
    print("b. restar")
    print("c. multiplicar")
    print("d. dividir")
    print("e. potencia")
    print("f. radicacion")
    print("g. salir")
    print("********************************")
    
    opcion = input("elije la opcion: ")

    if opcion == "a":
         num1 = input("ingrese el primer numero: ")
         num1 = int(num1)
         num2 = input("ingrese el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la suma es: ", num1 + num2)
   
    elif opcion == "b":
         num1 = input("ingrese el primer numero: ")
         num1 = int(num1)
         num2 = input("ingrese el segumdo numero: ")
         num2 = int(num2)
         print("el resultado de la resta es: ", num1 - num2)

    elif opcion == "c":
         num1 = input("ingrese el primer numero: ")
         num1 = int(num1)
         num2 = input("ingrese el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la multiplicacion es: ", num1 * num2)

    elif opcion == "d":
         num1 = input("ingrese el primer numero: ")
         num1 = int(num1)
         num2 = input("ingrese el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la division es: ", num1 / num2) 

    elif opcion == "e":
         num1 = input("ingrese el primer numero: ")
         num1 = int(num1)
         num2 = input("ingrese el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la potencia es: ", num1 ** num2)

    elif opcion == "f": 
         num1 = input("ingrese el primer numero: ")
         num1 = int(num1)
         num2 = input("imgrese el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la radicacion es: ", num1**(1/num2))

    elif opcion == "g":
        print("gracias por usar mi calculadora")
        break

    else:
     print("opcion incorrecta,intente de nuevo")


    print("*************************************")
    print("********hasta pronto*****************")
    print("*************************************")