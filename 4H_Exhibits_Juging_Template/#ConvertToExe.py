#program:       ConvertToExe
#purpose:       is a game
#progamer:      Madison Arndt 10/26/2023

import PyInstaller.__main__
import os

_FP = os.path.dirname(os.path.abspath(__file__))


#old specs
try:
    os.remove(f"{_FP}/Main.spec")
except:
    print("failed .spec removal")
    
#settings file
try:
    os.remove(f"{_FP}/Suport/Settings.txt")
except:
    print("failed Settings.txt removal")

#testDrs
TestDrsPath = ["Test Copyed files","Test Eval Forms"]
for Td in TestDrsPath:
    try:
        os.remove(f"{_FP}/TestDR/{Td}")
    except:
        print(f"failed {Td} Removal")
        


opt = [f'{_FP}/Main.py',
       #'--noconsole',
       '--noconfirm',
       '--onefile',
       #icon
       f"--add-data={_FP}/GUIs/AppIcon.ico:GUIs",
       f'--icon={_FP}/GUIs/AppIcon.ico'
       ]


#cleen app
opt.append("--clean")

#run app maker
PyInstaller.__main__.run(opt)

AppPath = f"{_FP}/dist/Main.exe"
from GUIs.Main_GUI import APLICATION_NAME
for p in __pycache__Path:
    try:
        os.remove(f'{_FP}/dist/{APLICATION_NAME}.exe')
    except:
        print(f"failed removal of old app")
try:
    os.rename(AppPath, f'{_FP}/dist/{APLICATION_NAME}.exe')
except:
    print(f"Failed to rename new Compiled App")
    
#cleen files
__pycache__Path = ["","Suport/","GUIs/","Drivers/"]
for p in __pycache__Path:
    try:
        os.remove(f"{_FP}/{p}__pycache__")
    except:
        print(f"failed {p}__pycache__ Removal")



















