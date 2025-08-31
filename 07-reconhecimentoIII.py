from random import randint
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os

def cria_audio(audio, mensagem):
    tts = gTTS(mensagem, lang="pt-br")
    tts.save(audio)
    playsound(audio)
    os.remove(audio)
    
cria_audio("dados/welcome.mp3", "Escolha um número entre 1 a 10")

recon = sr.Recognizer()
with sr.Microphone() as source:
    print("Diga alguma coisa:")
    audio = recon.listen(source)
    
numero_texto = recon.recognize_google(audio, language="pt-br")

resultado = randint(1, 10)
print(resultado)

if numero_texto == resultado:
    cria_audio("dados/venceu.mp3", "Parabéns. Você acertou o número")
else:
    cria_audio("dados/perdeu.mp3", "Infelizmente você errou. Tente novamente!")