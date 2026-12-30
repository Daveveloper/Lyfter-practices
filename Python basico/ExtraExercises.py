print("Mi nombre es Dave Araya!")
print("Tengo 36 años.")
print("Mi color favorito es el azul.")
print("Mi comida favorita son las hamburgesas.")

age = 36
print("Dentro de 10 años tendré", age + 10, "años.")

meters = 5
print(meters, "metros son", meters * 100, "centímetros.")


pizza_slices = 25
people = 4
slices_per_person = pizza_slices / people
print("Cada persona recibirá", slices_per_person, "rebanadas de pizza.")

has_ticket = False
is_adult = True
has_permission = True

age = 20
minimum_age = 18
if age >= minimum_age:
  print("Eres mayor de edad, tienes boleto?")
  if has_ticket:
    print("Tienes boleto, puedes entrar al club.")
  else :
    print("No tienes boleto, no puedes entrar al club.")

favorite_color = "rojo"
guess_color = input("Adivina mi color favorito: ")


while guess_color.lower() != favorite_color:
    print("¡Incorrecto! Intenta de nuevo.")
    guess_color = input("Adivina mi color favorito: ")

print("Correcto! ¡Gracias por jugar!")
