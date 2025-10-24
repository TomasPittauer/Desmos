import pyautogui
import time

def type_vertical_bar():
    pyautogui.hotkey('altright', 'w')

def type_zavorka():
    pyautogui.moveTo(135, 1003)
    pyautogui.click()
    pyautogui.moveTo(619, 885)
    pyautogui.click()
    pyautogui.moveTo(567, 439)
    pyautogui.click()
    pyautogui.moveTo(567, 239)
    pyautogui.click()


pyautogui.hotkey('alt', 'tab')
pyautogui.moveTo(273, 240)
pyautogui.click()

pyautogui.write('max(')
type_vertical_bar()  # types |
pyautogui.write('x-1')
type_vertical_bar()  # types |
pyautogui.write(',')
type_vertical_bar()  # types |
pyautogui.write('y-1')
type_vertical_bar()  # types |
type_zavorka()
pyautogui.write('=1.5')

