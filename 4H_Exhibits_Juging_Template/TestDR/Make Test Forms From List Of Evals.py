__Program__     = "Make Test Forms From List Of Evals"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/17/2025"
__Version__     = "0.0.1"
__Time__        = "0000:00:00: 00:45:00"
__Update__      = ""
__Info__        = ""


#Imports
import os,io,sys



#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}: {__Time__}"]

#get path
if getattr(sys, 'frozen', False):
    selfDrPath = os.path.dirname(sys.executable)
elif __file__:
    selfDrPath = os.path.dirname(__file__)

#read list
evalList = ""
with io.open(f'{selfDrPath}/4-H Eval List.txt', 'r', encoding='utf-8') as file:
    evalList += file.read()
    file.close()

#format list
evalList = evalList.split(".docx\n")
evalList.pop()

os.makedirs(f'{selfDrPath}/Test Copyed files')
os.makedirs(f'{selfDrPath}/Test Eval Forms')


#Make each file to file
for e in evalList:
    with io.open(f'{selfDrPath}/Test Eval Forms/{e}.txt', "w", encoding='utf-8') as py:
        py.write(e)
        py.close()





















