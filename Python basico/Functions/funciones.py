#  Cree una función que reciba un texto y un carácter, y retorne cuántas veces aparece ese carácter en el texto

def char_counter(word, target_char):
    counter = 0
    for char in word:
        if char == target_char:
            counter += 1

    return counter


counter = char_counter("programacion", "o")
print(f"Se han encontrado {counter} veces el caracter")

#  Cree una función que reciba una lista de palabras y un número n, y retorne una nueva lista con solo las palabras que tengan más de n letras


def look_for_words_greater_than_n(words_list, n):
    words_greater_than_n = []
    for word in words_list:
        if len(word) > n:
            words_greater_than_n.append(word)

    return words_greater_than_n


final_words_list = look_for_words_greater_than_n(
    ["Doom", "Spiderman", "Hulk", "Antman"], 4)
print(f"palabras: {final_words_list}")

# Cree una función que reciba un string y retorne cuántas vocales contiene


def vowels_counter(word):
    vowels = ('a', 'e', 'i', 'o', 'u')
    counter = 0
    for char in word.lower():
        if char in vowels:
            counter += 1

    return counter


num_vowels = vowels_counter("Deivid")
print(f"{num_vowels} vocal(es) encontrada(s)")
