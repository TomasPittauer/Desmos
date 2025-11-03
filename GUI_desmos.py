import time
import tkinter as tk

import pyautogui


def on_click(event):
    print(f"Clicked at: ({event.x}, {event.y})")
    points.append((event.x, event.y))
    # Optionally draw the point
    canvas.create_oval(event.x-2, event.y-2, event.x+2, event.y+2, fill="red")

points = []

root = tk.Tk()
root.title("Click Capture")

canvas = tk.Canvas(root, width=1920, height=1080, bg="white")
canvas.pack()

canvas.bind("<Button-1>", on_click)  # Bind left mouse button click

root.mainloop()

print(points[0])



pyautogui.moveTo(597, 1046)
time.sleep(0.1)
pyautogui.click()
time.sleep(0.1)
pyautogui.moveTo(273, 240)
pyautogui.click()

for p in points:
    # p is already a tuple like (x, y), so use it directly
    pyautogui.write("()")
    pyautogui.press('left')
    pyautogui.write(f"{p[0]},-{p[1]}")
    pyautogui.press('right') # or just pyautogui.write(str(p))
    pyautogui.write(",")
    time.sleep(0.1)

pyautogui.press('backspace')

pyautogui.moveTo(542, 175)
time.sleep(0.1)
pyautogui.click()
pyautogui.moveTo(83, 256)
time.sleep(0.1)
pyautogui.click()
pyautogui.moveTo(346, 515)
time.sleep(0.1)
pyautogui.click()