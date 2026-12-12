import random
print(" bola-8")
print("preguntame por si o por no")

respuestas = ["si, definitivamente",
              "absolutamente",
              "quizas....",
              "preguntame despues",
              "NO!",
              "probablemente no",
              "altas probabilidades"
]

pregunta = input("tu pregunta: ")

if pregunta.strip()== "":
    print("porfavor hace una pregunta!")
else:
    resultado = random.choice(respuestas)
    print("tu pregunta: " , pregunta)
    print("bola-8: " , resultado)