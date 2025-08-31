from random import randint
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
import sys
import so_funcoes
import webbrowser


def cria_audio(audio, mensagem):
    tts = gTTS(mensagem, lang="pt-br")
    tts.save(audio)
    playsound(audio)
    os.remove(audio)
    
def monitora_audio():
    recon = sr.Recognizer()
    with sr.Microphone() as source:
        while True:
            print("Diga alguma coisa:")
            audio = recon.listen(source)
            try:
                mensagem = recon.recognize_google(audio, language="pt-br")
                mensagem = mensagem.lower()
                if "pesquisar" in mensagem:
                    cria_audio("dados/mensagem.mp3", "O que você gostaria de pesquisar?")
                    audio2 = recon.listen(source)
                    pesquisa = recon.recognize_google(audio2, language="pt-br")
                    pesquisa = pesquisa.lower()
                    pesquisa_web(pesquisa);

                executa_comandos(mensagem)
                break
            except sr.UnknownValueError:
                pass
            except sr.RequestError:
                pass
        return mensagem
    
def executa_comandos(acao):
    if "fechar assistente" in acao:
        sys.exit()
    elif "horas" in acao:
        cria_audio("dados/mensagem.mp3", so_funcoes.verifica_hora())

def pesquisa_web(acao):
    url = f"https://www.google.com/search?q={acao.replace(' ', '+')}"
    webbrowser.open(url)
    
def main():
    cria_audio("dados/welcome.mp3", "Olá, sou Polaris. Em que posso lhe ajudar?")
    while True:
        monitora_audio()
        
main()