import os
import speech_recognition as sr
import random
import time

def speech():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Pronuncia la palabra ahora!")
        audio = r.listen(source)

    # recognize speech using Google Speech Recognition
    try:
        return (r.recognize_google(audio, language="fr-FR"))
    except sr.UnknownValueError:
        print("No se entendió nadita de nada")
    except sr.RequestError as e:
        print("No podemos conectar; {0}".format(e))


niveles = {
    "facil": ["agenda", "ami", "souris"],
    "intermedio": ["ordinateur", "algorithme", "développeur"],
    "dificil": ["réseau neuronal", "apprentissage automatique", "intelligence artificielle"]
}

puntaje = 0
while True:
    print('1. Jugar')
    print('2. Salir')
    selec=input('ingrese valor')

    if selec == '1':
        dif = input(f'seleccione dificultad {niveles.keys()}')
        try:
            for i in range(5):
                palabra = random.choice(niveles[dif])
                print('La palabra es', palabra, 'Preparado?')
                value = speech()
                if value!=None:
                    print('dijiste',value)
                if value == palabra:
                    print('ganaste!!')
                    puntaje +=1
                else:
                    print('perdiste')
                time.sleep(2)
                print('vamos con la siguiente')
        except:
            print('dificutad seleccionada incorrecta')
    
    else:
        break



