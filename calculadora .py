
def funtion(numero1,numero2,operation):
    if operation == ("+"):
        return numero1+numero2
    elif operation == ("-"):
        return numero1-numero2
    elif  operation== ("*"):
        return numero1*numero2
    elif operation==("/"):
        return numero1/numero2

    







## custumer 
valor1 = float (input("valor1"))
valor2 = float (input("valor 2"))
operation = input( "que quieres hacer +-*/ ?" )



resultado= funtion (valor1,valor2,operation)

print("el total es", resultado)