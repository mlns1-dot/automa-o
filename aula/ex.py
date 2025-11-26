import pyautogui
pyautogui.moveTo(500, 300, duration=1)

pyautogui.click()         # clique padrão
pyautogui.doubleClick()   # clique duplo

pyautogui.write("Olá, PyAutoGUI!", interval=0.1)

pyautogui.press("enter")
pyautogui.hotkey("ctrl", "c")  # exemplo: copiar

img = pyautogui.screenshot()
img.save("tela.png")

pyautogui.locateOnScreen('botao.png')
pyautogui.locateCenterOnScreen('campo.png')

pyautogui.hotkey('ctrl','a')
pyautogui.hotkey('ctrl','c')
pyautogui.hotkey('ctrl','v')

pyautogui.FAILSAFE = True

