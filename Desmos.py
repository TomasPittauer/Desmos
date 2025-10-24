import pyautogui
import time

def type_vertical_bar():
    pyautogui.hotkey('altright', 'w')

def squared():
    pyautogui.moveTo(135, 1003) #Icon
    pyautogui.click()
    pyautogui.moveTo(705, 835) # squared
    pyautogui.click()
    pyautogui.moveTo(567, 439) # close icon
    pyautogui.click()
    pyautogui.moveTo(567, 239) # click into pole
    pyautogui.click()

def type_zavorka():
    pyautogui.moveTo(135, 1003) #Icon
    pyautogui.click()
    pyautogui.moveTo(619, 885) # )
    pyautogui.click()
    pyautogui.moveTo(567, 439) # close icon
    pyautogui.click()
    pyautogui.moveTo(567, 239) # click into pole
    pyautogui.click()

def type_plus():
    pyautogui.moveTo(135, 1003)  # Icon
    pyautogui.click()
    pyautogui.moveTo(1214, 989)  # +
    pyautogui.click()
    pyautogui.moveTo(567, 439)  # close icon
    pyautogui.click()
    pyautogui.moveTo(567, 239)  # click into pole
    pyautogui.click()

def make_a_square(a,b,size):
    pyautogui.write('max(')
    type_vertical_bar()
    pyautogui.write(f"x-{a}")
    type_vertical_bar()
    pyautogui.write(',')
    type_vertical_bar()
    pyautogui.write(f"y-{b}")
    type_vertical_bar()
    type_zavorka()
    pyautogui.write(f"={size}")

def make_a_circle(a,b,size):
    pyautogui.write(f"(x-{a}")
    type_zavorka()
    squared()
    type_plus()
    pyautogui.write(f"(y-{b}")
    type_zavorka()
    squared()
    pyautogui.write(f"={size}")


vstup = input("Zadejte hodnoty x, y a velikost oddělené čárkami: ")
type = input("chceš 1.čtverec 2.kruh:")

hodnoty = [p.strip() for p in vstup.split(",")]

x = int(hodnoty[0])
y = int(hodnoty[1])
size = int(hodnoty[2])

pyautogui.hotkey('alt', 'tab')
pyautogui.moveTo(273, 240)
pyautogui.click()

if type == "1":
    make_a_square(x,y,size)
elif type == "2":
    make_a_circle(x,y,size)


