__Program__     = "Main_GUI"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/8/2025"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""



#presets
FG = "white"
BG = "Black"
ACCENT = "Green"
APLICATION_NAME = "4-H Exhibits"
EXCEL_FILE_TYPES = [('excel files', '*.XLS'),('excel files', '*.XLSX'),
                    ('excel files', '*.XLSB')]

#Imports
import sys,os
from tkinter import simpledialog as SD
try:
    from . import Copy_Evaluations_GUI as CEG
except:
    import Copy_Evaluations_GUI as CEG
    
TK =  CEG.TK#tkinter
MB = CEG.MB#mesagebox
FD = CEG.FD#filediolog
FG = CEG.FG#
BG = CEG.BG#
ESP = CEG.ESP# EvalSelectPopup_GUI
ACCENT = CEG.ACCENT


#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}"]
VersionLst += CEG.VersionLst


#get file path
def resource_path(relative_path):    
    try:       
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

#set icon path
ICON = resource_path(f"GUIs/AppIcon.ico")


class MainGUI(TK.Tk):
    def __init__(self,FrmName=APLICATION_NAME,fg=FG,bg=BG,accent=ACCENT,**args):
        TK.Tk.__init__(self,**args)
        
        #self.iconbitmap(default = icon)
        self.protocol("FrmName", self.Close)
        self.title(APLICATION_NAME)#title of widow
        #self.iconbitmap(default = icon)

        """menuSettings = {"tearoff":False,"bg":bg,"fg":fg,
                       "activebackground":bg}

        self._Menu = TK.Menu(self,**menuSettings)
        self.config(menu=self._Menu)

        #menu option
        file = TK.Menu(self._Menu, **menuSettings)
        self._Menu.add_cascade(label ='File', menu = file)
        file.add_command(label ='New File', command = None)"""
        

        #frame
        self.FrmCopyPtpsEvalFrm = CEG.CopyPartisapantEvalForm(parent=self,
                                                               fg=fg,bg=bg,
                                                               accent=accent)
        self.FrmCopyPtpsEvalFrm.pack()
        self.update()
        
        #set in midle of screen
        _x = (self.winfo_screenwidth()/2) - (self.winfo_width()/2)
        _y = (self.winfo_screenheight()/2) - (self.winfo_height()/2)
        #size (X)x(Y) location  +(X)+(Y)
        self.geometry(f"+%d+%d" % (_x, _y))
        self.config(bg=bg,highlightthickness=2,
                              highlightbackground = accent,
                              highlightcolor = accent)#collor
        self.update()

        #prevent resizing
        self.resizable(width = False, height = False)

        #popups
        self.SltEvalPop = ESP.EvalSelectPopups(parent=self,fg=fg,bg=bg,accent=accent)

    def Close(self):
        try:
            self.quit()
        except:
            pass
        try:
            self.destroy()
        except:
            pass
        sys.exit()

    def AskExcelFilePath(self):
        MB.showinfo('information',
                        'Please set path to exibiter excel spreadsheet')
        path = FD.askopenfilename(filetypes=EXCEL_FILE_TYPES)
        if path == "":
            if self._Settings["Excel Sheet Path"] == None:
                self.SetExcelFilePath()
            return

        return path


    def AskTeplateFilePath(self):
        path = FD.askdirectory()
        if path == "":
            if self._Settings["Teplate File Path"] == None:
                self.SetTeplateFilePath()
            return

        return path

    def SelectEvalPop(self,reason,prj,evals,prjArea,subClas):
        return self.SltEvalPop.Run(reason=reason,prj=prj,
                                    evals=evals,prjArea=prjArea,
                                    subClas=subClas)
        





#run from this py
if __name__ == "__main__":
    'Error.VersionRecordsLog(pyName=__Program__,msg=VersionLst)'
    m = MainGUI()
















