import requests
from speech import listen
from tts import speak
from commands import run_command

url = "http://localhost:11434/api/chat"

messages = [
    {"role": "system", "content": "You are Jarvis, a helpful AI assistant."}
]

while True:
    user_input = listen()

    if user_input == "":
        continue

    if "exit" in user_input:
        speak("Goodbye!")
        break

    # Try system command first
    command_response = run_command(user_input)
    if command_response:
        speak(command_response)
        continue

    messages.append({"role": "user", "content": user_input})

    response = requests.post(url, json={
        "model": "llama3",
        "messages": messages,
        "stream": False
    })

    reply = response.json()["message"]["content"]

    speak(reply)

    messages.append({"role": "assistant", "content": reply})