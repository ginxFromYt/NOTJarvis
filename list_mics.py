import pyaudio

p = pyaudio.PyAudio()

print("Active microphones:")
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    # Only list devices with input channels (>0)
    if info["maxInputChannels"] > 0:
        print(f"Mic {i}: {info['name']} (Channels: {info['maxInputChannels']})")

p.terminate()