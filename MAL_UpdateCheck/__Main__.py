__Program__     = "MAL_UpdateCheck.Main"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/24/2025"
__Version__     = "0.0.1"
__Time__        = "0000:00:00: 01:46:00"
__Update__      = ""
__Info__        = ""
TestModual      = []

#12:00 - 1:45 + 3:10 - 5:30

print(__Program__,"Tests")

#Imports
import tkinter as TK
from tkinter import filedialog as FD
import sys
import webbrowser
try:
    from . import XML_Translation as _XML_Translation
    from . import ListDefs as _ListDefs
except:
    import XML_Translation as _XML_Translation
    import ListDefs as _ListDefs
    
Error = _XML_Translation.Error
os = Error.os
io = Error.io

MALURL = _ListDefs.MALURL


#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}: {__Time__}"]
VersionLst += _XML_Translation.VersionLst
VersionLst += _ListDefs.VersionLst

DisplayOrder = ['Watching','On-hold','Plan to watch','Completed','Dropped']
EXCEL_FILE_TYPES = [('excel files', '*.XLS'),('excel files', '*.XLSX'),
                    ('excel files', '*.XLSB')]

BG="black"
FG="red"



class MAL_UpdateCheck:
    MAL_MAL = _XML_Translation.MAL_MAL#(fileContents=)
    StreemMAL = _XML_Translation.StreemMAL#(fileContents=)

    FilterStreem = _ListDefs.FilterStreem
    FilterMal = _ListDefs.FilterMal
    _FillterLists = _ListDefs.FillterLists_

    malList = None
    streemList = None
    _streemPath = None
    _malPath = None
    
    def __init__(self,bg=BG,fg=FG,error=False):
        self._Error = error
        self.frm = TK.Tk()

        self.frm.title("MAL_UpdateCheck")
        self.frm.geometry('+341+285')
        self.frm.config(bg=bg,highlightthickness=2,
                              highlightbackground = fg,
                              highlightcolor = fg)#collor

        _listSettings={"background":bg, "highlightthickness":2,
                       "foreground":fg, "highlightbackground":fg,
                       "highlightcolor":fg,"justify":'left',
                       "borderwidth":0,"selectbackground":fg,
                       "selectforeground":fg,"exportselection":False}


        
        TK.Button(self.frm,text = 'Open Sream MAL',fg=bg,bg=fg,
                  command = self.OpenSteemlst).grid(row = 1,column = 1)
        
        TK.Button(self.frm,text = 'Open MAL MAL',fg=bg,bg=fg,
                  command = self.OpenMalList).grid(row = 1,column = 3)
        
        TK.Button(self.frm,text = 'Run',fg=bg,bg=fg,
                  command = self._Run).grid(row = 2,column = 2)

        self._streemListBoxstr = TK.StringVar(value=[])
        self.streemListBox = TK.Listbox(self.frm,selectmode = 'single',
                                        height = 25,width = 50,
                                        listvariable=self._streemListBoxstr)
        self.streemListBox.config(_listSettings)
        self.streemListBox.grid(row = 2,column = 1)
        self.streemListBox.bind('<<ListboxSelect>>', self._ItemSelected)

        self._malListBoxstr = TK.StringVar(value=[])
        self.malListBox = TK.Listbox(self.frm,selectmode = 'single',
                                     height = 25,width = 50,
                                     listvariable=self._malListBoxstr)
        self.malListBox.config(_listSettings)
        self.malListBox.grid(row = 2,column = 3)
        self.malListBox.bind('<<ListboxSelect>>', self._ItemSelected)



    def _Run(self):
        self.FilterStreem()
        self.FilterMal()
        self._streemListBoxstr.set(self._DisplayListFormat(self.streemList))
        self._malListBoxstr.set(self._DisplayListFormat(self.malList))


    def OpenSteemlst(self,ask=True,setlst=True):
        if ask or self._streemPath == None:
            self._streemPath = self._AskFile()
    
        if self._streemPath != "":
            streemList = self._Read(self._streemPath)
            streemList = self.StreemMAL(fileContents=streemList)
            if setlst:
                self.streemList = streemList
                self._streemListBoxstr.set(self._DisplayListFormat(self.streemList))
            else:
                return streemList

    def OpenMalList(self,ask=True,setlst=True):
        if ask or self._malPath == None:
            self._malPath = self._AskFile()
            
        if self._malPath != "":
            malList = self._Read(self._malPath)
            malList = self.MAL_MAL(fileContents=malList)
            if setlst:
                self.malList = malList
                self._malListBoxstr.set(self._DisplayListFormat(malList))
            else:
                return malList

    def _Read(self,path):
        contents = ""
        with io.open(path, 'r', encoding='utf-8') as file:
            contents += file.read()
            file.close()

        return contents

    def _AskFile(self):
        print("limmit types")
        path = FD.askopenfilename()#filetypes=EXCEL_FILE_TYPES)
        if path != "":
            return path

    def OpenURL(self,url):
        webbrowser.open(url)

    def _ItemSelected(self,event):
        try:
            selected = event.widget.get(event.widget.curselection()[0])
            print(selected)
        except:
            return
        #get id
        selected = selected.replace("          ","")
        index = selected.index(":")
        selected = selected[:index]

        self.OpenURL(f"{MALURL}{selected}")
        
        self.streemListBox.selection_clear(0, TK.END)
        self.malListBox.selection_clear(0, TK.END)

    def _DisplayListFormat(self,lst):
        retar = []
        for status in DisplayOrder:
            retar.append(status)
            try:
                for name,ID in lst[status].items():
                    ID = self.IDStrip(ID)
                    displayName = f"          {ID}: {name}"
                    retar.append(displayName)
            except:
                if self._Error:
                    raise
        return retar

    def IDStrip(self,ID):
        ID = ID.replace(MALURL,"")
        ID = ID.replace("/","")
        return ID
                
                            
                    

                









st = Error.time.time()
Error.LenTime(st)
Error.Log(f"","Log.txt")

try:
    pass

except Exception as e:
    if self._Error:
        raise
    Error.UploadError([__Program__,__Version__,"class","def",
                       f"mesage",e],"Small Apps")






""" blank modual test def
###########################################################################
############################### Test ######################################
###########################################################################

def _moduleTests():
    '''{f"{__Program__}.Name":{"Prog":None,
                             "I":[{}],
                             "Q":[]}}'''
    Pass = []
    Fail = []
    Null = []

    noItestDefs = {}

    p,f,n = Error.TestDefs.NoIdefTest(noItestDefs)
    Pass += p
    Fail += f
    Null += n
    
    testDefs = {}
    
    p,f,n = Error.TestDefs.DefTest(testDefs)
    Pass += p
    Fail += f
    Null += n

    return Pass,Fail,Null

TestModual.append(_ModualTests)
"""


#run from this py
if __name__ == "__main__":
    #print Versions
    Error.VersionRecordsLog(pyName=__Program__,msg=VersionLst)
    #Pass,Fail,Null = _ModualTests()

    C = MAL_UpdateCheck(error=True)













