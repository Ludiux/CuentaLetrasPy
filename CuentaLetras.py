print("Give me a word and I'll tell you its length")

programIsOn = True

while programIsOn:
    palabras = input("""what's your word??
""")
    cantidad_letras = len(palabras)

    if " " not in palabras:
        print("Your word has...", cantidad_letras, "Letters!")
    else:
        print("That's more than one word!")

    continuar = input("Wanna Continue? Type Y if Yes, and N To finish ('N' is for default): ")

    if continuar.upper() == "Y":
        pass  # no hace nada, simplemente repite el ciclo
    else:
        programIsOn = False
print("The End")