__Program__     = "Main_Driver"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/9/2025"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""


#Imports
try:
    from . import Copy_Evaluations_Driver
except:
    import Copy_Evaluations_Driver


#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}"]
VersionLst += Copy_Evaluations_Driver.VersionLst


class MainDriver:
    def __init__(self,MainGUI,Main):
        #main prog
        self.Main = Main
        #GUI
        self.GUI = MainGUI
        #Sub Drivers
        CPED = Copy_Evaluations_Driver.CopyPartisapantEvalDR
        self.CEvalFmDr = CPED(GUI=self.GUI.FrmCopyPtpsEvalFrm,
                              MainDriver=self)
        


    def Close(self):
        self.GUI.Close()

    def mainloop(self):
        self.GUI.mainloop()


############################################################################
################################# Ask user #################################
############################################################################
    def AskExcelFilePath(self):
        return self.GUI.AskExcelFilePath()

    def AskTeplateFilePath(self):
        return self.GUI.AskTeplateFilePath()


############################################################################
#################################### Get ###################################
############################################################################
    def GetAllProjectAreas(self):
        return self.Main.GetAllProjectAreas()

    def GetEncampmets(self):
        return self.Main.GetEncampmets()

    def GetRecordsUsingID(self,ID):
        return self.Main.GetRecordsUsingID(ID=ID)

    def GetLstOfEntryRecords(self):
        return self.Main.GetLstOfEntryRecords()

    def GetRecordID(self,record):
        return self.Main.GetRecordID(record=record)

############################################################################
################################## tasks ###################################
############################################################################
    def FilterRecords(self,records,key,name):
        return self.Main.FilterRecords(records=records,key=key,name=name)
    
    def RemoveLaFromLb(self,LA:list,LB:list):
        return self.Main.RemoveLaFromLb(LA=LA,LB=LB)
                    
    def MergLaFromLb(self,LA:list,LB:list):
        return self.Main.MergLaFromLb(LA=LA,LB=LB)

    def EvaluatonNameFormat(self,record):
        return self.Main.EvaluatonNameFormat(record=record)

    def RunEvaluatonCloning(self,destPath,records):
        self.Main.RunEvaluatonCloning(destPath=destPath,
                                     records=records)

    def StartCopyEvalFrm(self):
        self.CEvalFmDr.Clear()

    def SelectEvalPop(self,reason,prj,evals,prjArea,subClas):
        return self.GUI.SelectEvalPop(reason=reason,prj=prj,evals=evals,
                                           prjArea=prjArea,subClas=subClas)





#run from this py
if __name__ == "__main__":
    from THEMADHOOD.Library.AplicationsRepos._4H_Exibits_Juging_Template.GUIs.Main_GUI import MainGUI
    
    gui = MainGUI()

    class MainTest():
        setings={"name":"N"}
        def __init__(self):
            pass
        def GetEncampmets(self):
            return ["First Encampmet",
                    "Second Encampmet",
                    "Third Encampmet",
                    "Forth Encampmet"]
        def GetAllProjectAreas(self):
            return ["a","b","c","d","e","f"]
        def FilterRecords(self,records,key,name):
            return [{"N":"z"},{"N":"y"},{"N":"x"},{"N":"w"},{"N":"v"}]
        def GetLstOfEntryRecords(self):
            return [{"PA":None,"E":None,"N":""}]
        def GetRecordID(self,record):
            return ["z","y","x","w","v"]
        def RemoveLaFromLb(self,LA:list,LB:list):
            lst = LB.copy()
            for i in LA:
                try:
                    lst.remove(i)
                except:
                    pass
            return lst
                    
        def MergLaFromLb(self,LA:list,LB:list):
            lst = LB.copy()
            for i in LA:
                if i not in lst:
                    lst.append(i)
            return lst
        def GetEvaluatonFormPath(self,projectArea):
            return ""
        def EvaluatonNameFormat(self,record):
            return ["","",""]
        def GetRecordsUsingID(self,ID):
            return [{},{},{}]
        def CreateEvaluatonDox(self,evalPath,destPath,name):
            pass

    M = MainTest()

    MD = MainDriver(MainGUI=gui,Main=M)
















