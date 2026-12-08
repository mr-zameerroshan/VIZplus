import subprocess
import sys
import time

phrase = ""
count = 0

# Windows SAPI5 rate is roughly -10 to +10; adjust to taste
code = (
    "import pyttsx3; "
    "e = pyttsx3.init(); "
    "e.setProperty('rate', int(e.getProperty('rate') *0.5)); "
    f"e.say({phrase!r}); "
    "e.runAndWait()"
)

print("Speaking continuously. Press Ctrl+C to stop.")
try:
    while True:
        subprocess.run([sys.executable, "-c", code], check=False)
        count += 1
        print(f"Spoke #{count}")
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nStopped.")