###
# EXERCICIS (while)
###

# Exercici 1: Compte enrere
# Imprimeix els números del 10 a l'1 fent servir un bucle while.
i = 0
compte = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
compte_enrrere = compte[::-1]
print(compte_enrrere)
while i<10:
    print(compte_enrrere[i])
    i = i+1

# Exercici 2: Suma de números parells (while)
# Calcula la suma dels números parells entre 1 i 20 (inclosos) fent servir un bucle while.
numero = 1
contador = 0
suma = 0
while numero < 20:
    if numero % 2 == 0:
        suma = suma + numero
        contador = contador + 1
    numero = numero +1 
print("La suma de nombres enters es: ", suma)
print(("s'han fet un total de %d sumes", contador))

# Exercici 3: Factorial d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Calcula el seu factorial fent servir un bucle while.
# El factorial d'un número enter positiu és el producte de tots els números de l'1 fins a aquest número. Per exemple, el factorial de 5
# 5! = 5 x 4 x 3 x 2 x 1 = 120.
nombre = int(input("Introdueix un nombre enter positiu: "))
factorial = 1
while factorial >= nombre:
    nombre = nombre * factorial
    factorial = factorial + 1
print(nombre)

# Exercici 4: Validació de contrasenya
# Demana a l'usuari que introdueixi una contrasenya.
# La contrasenya ha de tenir almenys 8 caràcters.
# Fes servir un bucle while per continuar demanant la contrasenya fins que compleixi els requisits.
# Si la contrasenya és vàlida, imprimeix "Contrasenya vàlida".
contraseña = str(input("introduce una contraseña de al menos 8 caracteres: \n"))
while len(contraseña) < 8: 
    input("contraseña inválida, tu contraseña es demasiado corta, como tu pixa\nvuelve a introducir una nueva contraseña: ")
print(f"contraseña válida, tu contraseña: {contraseña} mide más que tu pito en cm :) ")

# Exercici 5: Taula de multiplicar
# Demana a l'usuari que introdueixi un número.
# Imprimeix la taula de multiplicar d'aquest número (de l'1 al 10) fent servir un bucle while.
numero1 = int(input("introduce un numero entero qualquiera: "))
multiplicar = 1
while multiplicar <= 10:
    numero = numero1 * multiplicar
    multiplicar = multiplicar+1
    print(numero)
print(f"la taula del {numero1}")

# Exercici 6: Números primers fins a N
# Demana a l'usuari que introdueixi un número enter positiu N.
# Imprimeix tots els números primers menors o iguals que N fent servir un bucle while.
# Un número és primer si només és divisible per 1 i per ell mateix.
N = int(input("introduc un nombre entero: "))
while N >=1:
    if N % N ==0 and N % 1 == 0:
        print(N)
    else:
        N=N-1


# Exercici 7: Suma fins al zero
# Demana a l'usuari que introdueixi números enters.
# Ves sumant els números introduïts fins que l'usuari introdueixi el 0.
# Al final, imprimeix la suma total. El 0 només serveix per acabar i no s'ha de sumar.
suma = 0
while num != 0:
    num = input("Introdueix un nombre enter: \n")
    suma = suma + num

# Exercici 8: Comptar les xifres d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Comptabilitza quantes xifres té fent servir un bucle while.
# Finalment, imprimeix el nombre de xifres.

# Exercici 9: Seqüència de Fibonacci
# Demana a l'usuari quants termes de la seqüència de Fibonacci vol veure.
# Imprimeix aquest nombre de termes fent servir un bucle while.
# La seqüència comença per 0 i 1; cada terme següent és la suma dels dos anteriors.

# Exercici 10: Joc d'endevinar el número
# El número secret és el 7.
# Demana a l'usuari que provi d'endevinar-lo i continua demanant números amb un bucle while
# fins que l'encerti.
# Després de cada intent incorrecte, indica si el número secret és més gran o més petit.
