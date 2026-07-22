import pyautogui
import time
import pyperclip
from datetime import datetime

pyautogui.FAILSAFE= True

#Step 1: open chrome browser
pyautogui.hotkey("win","r")
time.sleep(1)
pyautogui.typewrite("chrome")
time.sleep(1)
pyautogui.press("enter")
time.sleep(2)
pyautogui.typewrite("https://www.livechennai.com/gold_silverrate.asp", interval=0.05)
time.sleep(1)
page_text=pyperclip.paste()
pyautogui.press("enter")
time.sleep(5)
pyautogui.hotkey("ctrl","a")
time.sleep(5)
pyautogui.hotkey("ctrl","c")
time.sleep(1)
pyautogui.hotkey("win","r")

time.sleep(1)

pyautogui.typewrite('wps', interval=0.1)

time.sleep(8)
pyautogui.press("enter")
time.sleep(2)
pyautogui.hotkey("ctrl","n")
time.sleep(1)


pyautogui.hotkey("ctrl", "v")
time.sleep(2)

# Paste the copied content
pyperclip.copy(page_text)
pyautogui.hotkey('ctrl', 'v')
time.sleep(5)
pyautogui.hotkey('ctrl','s')

filename = f"Report2_{datetime.now().strftime('%d-%m-%Y')}.xlsx"
pyautogui.write(filename, interval=0.05)
pyautogui.press('enter')