import os

while True:
    x = input("Enter what you want to speak : ")
    if x == "q":
        print("bye bye")
        break
    command = f"speak {x}"
    os.system(f'powershell -c "Add-Type –AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Speak(\'{command}\');"')





