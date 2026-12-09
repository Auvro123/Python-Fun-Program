import speech_recognition as sr 
import pyttsx3
import datetime
import pywhatkit
import wikipedia

listener = sr.Recognizer()
jarvis = pyttsx3.init()



def talk(text):
    jarvis.say(text)
    jarvis.runAndWait()
    
def take_command():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            if 'jarvis'in command: 
                command = command.replace('jarvis', '')
                print(command)
                
    except:
        pass
    return command


def run_jarvis():
    command = take_command()
    print(command)
    if 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M:%S %p')
        print(time)
        talk('The current time is ' + time)
        
    if 'play'  in command:
        song = command.replace('play', '')
        talk('playing ' + song)
        pywhatkit.playonyt(song)
    if 'tell me about' in command:
        look_for = command.replace('tell me about', '')
        info = wikipedia.summary(look_for, 1)
        talk(info)
    if 'play' in command:
        vdieo = command.replace('play', '')
        talk('playing ' + vdieo)
        pywhatkit.playonyt(vdieo)
    else:
        talk('sorry! I did not understand that command.') 
        
while True:
    run_jarvis()