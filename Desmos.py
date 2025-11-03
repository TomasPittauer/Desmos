import pyautogui
import time

def vertical_bar():
    pyautogui.hotkey('altright','shift','#')

def squared(x):
    pyautogui.hotkey('shift', '6')
    pyautogui.press(f"{x}")  # number
    pyautogui.press('down')

def zavorka():
    pyautogui.write("()")
    pyautogui.press('left') # dont forget to go "right" afterwards

def skip():
    pyautogui.press('right')

def make_a_square(a,b,size):
    pyautogui.write('max')
    zavorka()
    pyautogui.hotkey('altright','shift','#')
    pyautogui.write(f"x-{a}")
    pyautogui.hotkey('altright','shift','#')
    pyautogui.write(',')
    pyautogui.hotkey('altright','shift','#')
    pyautogui.write(f"y-{b}")
    pyautogui.hotkey('altright','shift','#')
    skip()
    pyautogui.write(f"={size}")

def make_a_circle(a,b,size):
    zavorka()
    pyautogui.write(f"x-{a}")
    skip()
    squared(2)
    pyautogui.write('+')
    zavorka()
    pyautogui.write(f"y-{b}")
    skip()
    squared(2)
    pyautogui.write(f"={size}")


vstup = input("Zadejte hodnoty x, y a velikost oddělené čárkami: ")
type = input("chceš 1.čtverec 2.kruh:")

hodnoty = [p.strip() for p in vstup.split(",")]

x = int(hodnoty[0])
y = int(hodnoty[1])
size = int(hodnoty[2])

pyautogui.hotkey('alt', 'tab')
time.sleep(1)
pyautogui.moveTo(273, 240)
pyautogui.click()

if type == "1":
    make_a_square(x,y,size)
elif type == "2":
    make_a_circle(x,y,size)


