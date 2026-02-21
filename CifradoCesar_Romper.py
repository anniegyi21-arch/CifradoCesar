# Importación de librerías necesarias
from langdetect import detect, LangDetectException
import string

# Conjunto de caracteres permitidos (letras minúsculas y números)
CONJUNTO = string.ascii_lowercase + "0123456789"


def descifrar_texto(mensaje_cifrado, clave, sentido):
    """
    Función que intenta descifrar un mensaje usando una clave y dirección
    (izquierda o derecha).
    """

    resultado = ""

    # Recorrido carácter por carácter
    for caracter in mensaje_cifrado:

        # Si el carácter no está en el alfabeto permitido, se deja igual
        if caracter not in CONJUNTO:
            resultado += caracter
        else:
            # Buscar la posición del carácter cifrado
            posicion = CONJUNTO.index(caracter)

            # Dependiendo del sentido se suma o resta la clave
            if sentido == "izquierda":
                nueva_pos = (posicion - clave) % len(CONJUNTO)
            else:
                nueva_pos = (posicion + clave) % len(CONJUNTO)

            # Se agrega el carácter descifrado
            resultado += CONJUNTO[nueva_pos]

    return resultado


def ataque_fuerza_bruta(mensaje):
    """
    Prueba todas las posibles claves para intentar descifrar el mensaje.
    Además detecta si el resultado está en español.
    """

    posibles_claves = range(len(CONJUNTO))

    # Pruebas hacia la izquierda
    print("\n Búsqueda en dirección IZQUIERDA \n")
    for k in posibles_claves:
        texto = descifrar_texto(mensaje, k, "izquierda")

        try:
            if detect(texto) == 'es':
                print(f"[IZQUIERDA] Clave encontrada: {k}")
                print(f"Resultado: {texto}\n")
        except LangDetectException:
            # Si no se puede detectar el idioma, se ignora
            continue

    # Pruebas hacia la derecha
    print("\n Búsqueda en dirección DERECHA \n")
    for k in posibles_claves:
        texto = descifrar_texto(mensaje, k, "derecha")

        try:
            if detect(texto) == 'es':
                print(f"[DERECHA] Clave encontrada: {k}")
                print(f"Resultado: {texto}\n")
        except LangDetectException:
            continue


# Programa principal
if __name__ == "__main__":
    entrada = input("Escribe el mensaje cifrado: ").lower()
    ataque_fuerza_bruta(entrada)