import pyautogui as gui

gui = gui

print("привіт! Я ваш помічник (просто тест) ми можете тут вписати то, що ви хочете по англ.")
idea = input()
print(f"ви вели {idea}, тепер я все це візьму і перепишу і поставлю на зображення або відеj у хром")

print("бере вже за роботу")

gui.sleep(3)

gui.click(890, 1050)
gui.sleep(3)

gui.click(960, 360)
gui.sleep(3)

gui.write(idea)
gui.sleep(3)

gui.press('enter')
gui.sleep(3)

gui.click(400, 185)
