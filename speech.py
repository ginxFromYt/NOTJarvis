import speech_recognition as sr

# Choose one active mic
MIC_INDEX = 4  # External Microphone (or 54 for headset)

def listen():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.pause_threshold = 0.8
    r.dynamic_energy_threshold = True

    with sr.Microphone(device_index=MIC_INDEX) as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source, phrase_time_limit=5)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except Exception as e:
        print("Error:", e)
        return ""