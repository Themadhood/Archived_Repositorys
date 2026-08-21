__Program__     = "Main"    
__Programer__   = "Themadhood Pequot"
__Date__        = "9/11/2024"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""



import ctypes
from threading import Thread
#pop = Thread(target=ctypes.windll.user32.MessageBoxW,
             #args=(0, "Now Loading your Aplication",
                                 #"Loding", 0))
#pop.start()

#Imports
try:
    from .GUIs import Main_GUI
    from .Suport import ReadExcel
    from .Suport import Settings
    from .Suport import EvaluationDeffs
    from .Suport import EntryRecordManipulate
    from .Drivers import Main_Driver
except:
    from GUIs import Main_GUI
    from Suport import ReadExcel
    from Suport import Settings
    from Suport import EvaluationDeffs
    from Suport import EntryRecordManipulate
    from Drivers import Main_Driver
sys = Settings.sys


#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}"]
VersionLst += ReadExcel.VersionLst
VersionLst += Settings.VersionLst
VersionLst += EvaluationDeffs.VersionLst
VersionLst += EntryRecordManipulate.VersionLst
VersionLst += Main_GUI.VersionLst
VersionLst += Main_Driver.VersionLst


class Main:
    GetTemplatePath = EvaluationDeffs.GetTemplatePath
    CloneTemplate = EvaluationDeffs.CloneTemplate
    RenameEvaluation = EvaluationDeffs.RenameEvaluation
    CloneXTemplates = EvaluationDeffs.CloneXTemplates
    EvaluatonNameFormat = EvaluationDeffs.EvaluatonNameFormat
    FilterEvals = EvaluationDeffs.FilterEvals

    
    def __init__(self):
        self._settings = Settings.LoadFile()

        #setup entry records backend
        self.EntryRecordDefs = EntryRecordManipulate.EntRecManipulate()

        #setup GUI
        _GUI = Main_GUI.MainGUI()
        self.Driver = Main_Driver.MainDriver(MainGUI=_GUI,Main=self)

        #get Records
        records = self.ReadExel()
        self.EntryRecordDefs.SetRecords(records=records)
            

        #Get and set keys
        if self._settings["ID"] == None:
            keys = self.EntryRecordDefs.Records[0]
            keys = list(keys)
            keys = ReadExcel.FindKeys(keys)

            for key,value in keys.items():
                self._settings[key] = value
            self.SaveSettings()

        self.EntryRecordDefs.SetKeys(self._settings)

        
        

        #start frm
        self.Driver.StartCopyEvalFrm()

    def mainloop(self):
        self.Driver.mainloop()

    def Close(self):
        self.Driver.Close()

    def UpdateSettings(self,key,newValue):
        if key in list(self._settings):
            self._settings[key] = newValue
            self.SaveSettings()

        print("settings update if non egsist")

    def SaveSettings(self):
        Settings.SaveFile(self._settings)

    def SelectEvalPop(self,reason,prj,evals,prjArea,subClas):
        return self.Driver.SelectEvalPop(reason=reason,prj=prj,
                                              evals=evals,prjArea=prjArea,
                                              subClas=subClas)
        

############################################################################
################################# Ask user #################################
############################################################################
    def AskExcelFilePath(self):
        return self.Driver.AskExcelFilePath()

    def AskTeplateFilePath(self):
        return self.Driver.AskTeplateFilePath()


############################################################################
#################################### Get ###################################
############################################################################
    def GetAllProjectAreas(self):
        projectAreas = self.EntryRecordDefs.GetAllProjectAreas()
        if projectAreas == []:
            records = self.ReadExel()
            projectAreas = self.GetAllProjectAreas()
        
        return projectAreas

    def GetEncampmets(self):
        encampments = self.EntryRecordDefs.GetEncampments()
        if encampments == []:
            records = self.ReadExel()
            encampments = self.GetEncampmets()
        return encampments

    def GetRecordsUsingID(self,ID):
        return self.EntryRecordDefs.GetRecordsUsingID(ID=ID)

    def GetEvaluatonFormPath(self,projectArea):
        pass
        #return self.Main.GetEvaluatonFormPath(projectArea=projectArea)

    def GetLstOfEntryRecords(self):
        records = self.EntryRecordDefs.Records
        if records == None:
            records = self.ReadExel()
        return records

    def GetRecordID(self,record):
        return self.EntryRecordDefs.GetRecordID(record=record)

    def GetSetting(self,key):
        if key in list(self._settings):
            return self._settings[key]

        print("settings update if non egsist")

############################################################################
################################## tasks ###################################
############################################################################
    def ReadExel(self):
        exPath = self._settings["Excel Path"]
        #set path
        if exPath == None:
            exPath = self.AskExcelFilePath()
            self.UpdateSettings(key="Excel Path",newValue = exPath)

        records = ReadExcel.ReadExcel(path=exPath)
        self.EntryRecordDefs.SetRecords(records=records)
        return records
        
    def FilterRecords(self,records,key,name):
        return self.EntryRecordDefs.FilterRecords(records=records,key=key,
                                                  name=name)
    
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

    def RunEvaluatonCloning(self,destPath,records):
        self.CloneXTemplates(records=records,DestinationPath=destPath)

    def Search(self,lstOfStr,text1):
        print("import and use regex")
        equivlents = {"and":["&","And"],
                      "And":["&","and"],
                      "&":["And","and"]}
        resalts = [i for i in lstOfStr if text1 in i]

        #add vals with equivlent
        for e,r in equivlents.items():
            for v in r:
                text2 = text1.replace(e,v)
                if text2 != text1:#time reduction
                    eResalts = [i for i in lstOfStr if text2 in i]

                    #prevent duplicats
                    while eResalts > []:
                        val = eResalts.pop()
                        if val not in resalts:
                            resalts.append(val)
        
        return resalts






#run from this py
if __name__ == "__main__":
    'Error.VersionRecordsLog(pyName=__Program__,msg=VersionLst)'
    
    M = Main()

    M.mainloop()
    
















