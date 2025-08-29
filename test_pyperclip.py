import pyperclip
import time

previous = pyperclip.paste()
while True:
    current = pyperclip.paste()
    if current != previous:
        print("Clipboard changed:", current)
        previous = current
        # break
    time.sleep(0.5)  # check clipboard every 0.5 seconds
