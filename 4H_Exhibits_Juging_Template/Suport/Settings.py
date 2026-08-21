__Program__     = "Settings"    
__Programer__   = "Themadhood Pequot"
__Date__        = "9/11/2024"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""



VersionLst = [f"{__Program__}: {__Version__}"]

#defalts
DefaltSettings = {"Evaluations Directory":None,
                  "Excel Path":None,

                  "Encampment":None,
                  "Name":None,
                  "Project Area":None,
                  "Sub Class":None,
                  "County":None,
                  "ID":None}

#Imports
import os,io,sys,datetime,time


#get file path
if getattr(sys, 'frozen', False):
    _FP = os.path.dirname(sys.executable)
elif __file__:
    _FP = os.path.dirname(__file__)




def _DctToStr(dct):
    #setup dct vars to be a py file
    st = ""
    keys = list(dct)
    for k in keys:
        st += f"{k}:\t"
        if type(dct[k]) == str:
            st += f"{dct[k]}"
        else:
            st += str(dct[k])
        st += f"\n"
    return st

def _StrToDct(string):
    #split lines
    lst = string.split("\n")

    #make dictonary
    dct = {}
    for setting in lst:
        if setting != "":
            key,value = setting.split(":\t")
            Lvalue = value.lower()

            #convert value to TFN
            if Lvalue == "none":
                value = None
            elif Lvalue == "false":
                value = False
            elif Lvalue == "true":
                value = True
                
            dct.update({key:value})
    return dct
    



def LoadFile():
    settings = ""
    #check for setings file
    if not os.path.exists(f'{_FP}/Settings.txt'):
        settings = DefaltSettings
        SaveFile(settings)

    else:
        #read file
        with io.open(f'{_FP}/Settings.txt', 'r', encoding='utf-8') as file:
            settings += file.read()
            file.close()
            
        #convert to usable dct
        settings = _StrToDct(settings)


        #get Year Modified
        yearMod = os.path.getmtime(f'{_FP}/Settings.txt')
        yearMod = datetime.datetime.fromtimestamp(yearMod)
        yearMod = yearMod.year

        #get Current year
        currYear = datetime.datetime.now()
        currYear = currYear.year

        #if values from previos years
        if currYear != yearMod:
            settings = DefaltSettings
            SaveFile(settings)
    
    return settings
        


def SaveFile(SettingsToSave):
    """
lastUpdated = Date
settings = {}
"""

    #reed saved settings
    if os.path.exists(f'{_FP}/Settings.txt'):
        settings = LoadFile()
    
        #compair settings
        for key,value in settings.items():
            if key not in SettingsToSave:#update SettingsToSave with missing values
                SettingsToSave.update({key:value})

    #write to file
    with io.open(f'{_FP}/Settings.txt', "w", encoding='utf-8') as py:
        py.write(_DctToStr(SettingsToSave))
        py.close()



if __name__ == "__main__":
    settings = LoadFile()
    print(settings)




