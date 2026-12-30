def read_file(path):
    with open(path, 'r', encoding='utf-8') as file:
        return file.read()


def write_line(path, content):
    with open(path, 'w', encoding='utf-8') as file:
        file.write(content.replace("\n", " "))


def count_words(path):
    content = read_file(path)
    words = content.split()
    print(f"Este archivo contiene {len(words)} palabras")


def convert_file_to_uppercase(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as file:
        with open(output_path, 'w', encoding='utf-8') as output_file:
            for line in file:
                output_file.write(line.upper())


def save_inputs(file_path):
    user_input = input("Ingrese su texto: ")
    with open(file_path, 'a') as file:
        file.write(f"\n{user_input}")

    print('El texto se agrego al final del archivo sin borrar el contenido anterior')


file_path = './public/file.txt'
content = read_file(file_path)
write_line('./public/new_file.txt', content)
count_words('./public/quijote.txt')
convert_file_to_uppercase(file_path, './public/Upper_words.txt')
save_inputs('./public/db.txt')
