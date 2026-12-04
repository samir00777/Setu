import time
import win32gui
from pywinauto import mouse
from pywinauto.keyboard import send_keys
from pywinauto.uia_element_info import UIAElementInfo
from pywinauto.controls.uiawrapper import UIAWrapper

def find_start_button():
    # Main taskbar plus the taskbar on a second monitor, if any
    for cls in ("Shell_TrayWnd", "Shell_SecondaryTrayWnd"):
        hwnd = win32gui.FindWindow(cls, None)
        print(f"{cls}: handle = {hwnd}")
        if not hwnd:
            continue
        taskbar = UIAWrapper(UIAElementInfo(hwnd))
        for btn in taskbar.descendants(control_type="Button"):
            name = btn.window_text()
            auto_id = btn.element_info.automation_id
            if auto_id == "StartButton" or name.strip().lower() == "start":
                return btn
    return None

time.sleep(1)
btn = find_start_button()

if btn:
    rect = btn.rectangle()
    x, y = rect.mid_point().x, rect.mid_point().y
    print("Start button at:", rect)
    mouse.click(button="left", coords=(x, y))
    print("Clicked Start button")
else:
    print("Start button not found, pressing the Windows key instead")
    send_keys("{VK_LWIN}")