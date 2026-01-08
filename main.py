def analizar_texto(texto):
    letras_unicas = []

    for n in texto.lower():
        if not n.isalpha():
            continue
        if n not in letras_unicas:
            letras_unicas.append(n)

    return letras_unicas


texto = "Python 2026 Python!"
resultado = analizar_texto(texto)

print("Letras únicas:", resultado)
print("Cantidad de letras únicas:", len(resultado))
