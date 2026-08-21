__Program__     = "Copy_Evaluations_GUI"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/8/2025"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""



VersionLst = [f"{__Program__}: {__Version__}"]


class CopyPartisapantEvalDR():

    def __init__(self,GUI,MainDriver):
        self._frm = GUI
        self._frm.PrjAreaSlctdPRG = self._PrjAreaSlctdPRG
        self._frm.EncmpSlctdPRG = self._EncmpSlctdPRG
        self._frm.AddPRG = self._AddPRG
        self._frm.RemovePRG = self._RemovePRG
        self._frm.RunPRG = self._RunPRG

        self._MainDriver = MainDriver


############################################################################
################################# GUI Progs ################################
############################################################################
    def _PrjAreaSlctdPRG(self):
        #get encampmets
        encampments = self._MainDriver.GetEncampmets()
        #set listBox
        self._SetEncampment(lst=encampments)


    def _EncmpSlctdPRG(self):
        #get records
        partisapants = self._MainDriver.GetLstOfEntryRecords()
        #filter records
        projectArea = self._GetSelectedPrjArea()
        partisapants = self._MainDriver.FilterRecords(records=partisapants,
                                                      key="ProjectArea",
                                                      name=projectArea)
        
        encampment = self._GetSelectedEncampment()
        partisapants = self._MainDriver.FilterRecords(records=partisapants,
                                                      key="Encampment",
                                                      name=encampment)
        
        partisapants = self._MainDriver.GetRecordID(record=partisapants)

        #remove partisapants alredy in run
        runpartisapants = self._GetRunPartisapants()
        partisapants = self._MainDriver.RemoveLaFromLb(LA=runpartisapants,
                                                       LB=partisapants)

        #Set listbox
        self._SetPartisapants(lst=partisapants)


    def _AddPRG(self):
        #get lists
        runpartisapants = self._GetRunPartisapants()
        partisapantsMove = self._GetSelectedPartisapants()
        #move partisapants to run
        runpartisapants = self._MainDriver.MergLaFromLb(LA=runpartisapants,
                                                        LB=partisapantsMove)
        #set run lstbox
        self._SetRunPartisapants(lst=runpartisapants)

        #get partisapants
        partisapants = self._GetPartisapantsList()
        partisapants = self._MainDriver.RemoveLaFromLb(LA=runpartisapants,
                                                       LB=partisapants)
        #set partisapants list
        self._SetPartisapants(lst=partisapants)


    def _RemovePRG(self):
        #get lists
        runpartisapants = self._GetRunPartisapants()
        partisapantsMove = self._GetSelectedPartisapantsToRun()
        
        runpartisapants = self._MainDriver.RemoveLaFromLb(LA=partisapantsMove,
                                                          LB=runpartisapants)
        #set run partisapants list
        self._SetRunPartisapants(lst=runpartisapants)
        
        #reset partisapants lst
        self._EncmpSlctdPRG()


    def _RunPRG(self):
        #get paths
        destinatonPath = self._GetDestinationPath()

        #Get partisapants name format
        runPartisapants = self._GetRunPartisapants()
        partisapantsRecords = self._MainDriver.GetRecordsUsingID(ID=runPartisapants)

        #run copy prosses
        self._MainDriver.RunEvaluatonCloning(destPath=destinatonPath,
                                             records=partisapantsRecords)
        
    
############################################################################
########################## Lst Item Selected ###############################
############################################################################
    def _GetSelectedPrjArea(self):
        return self._frm.GetSelectedPrjArea()
        
    def _GetSelectedEncampment(self):
        return self._frm.GetSelectedEncampment()

    def _GetSelectedPartisapants(self):
        return self._frm.GetSelectedPartisapants()

    def _GetSelectedPartisapantsToRun(self):
        return self._frm.GetSelectedPartisapantsToRun()

############################################################################
################################# set/Get ##################################
############################################################################
#ProjectArea
    def _SetProjectArea(self,lst:list):
        self._frm.SetProjectArea(lst=lst)
        
    def _GetProjectAreaList(self):
        return self._frm.GetProjectAreaList()
        
#encampmen
    def _SetEncampment(self,lst:list):
        self._frm.SetEncampment(lst=lst)
        
    def _GetEncampmentList(self):
        return self._frm.GetEncampmentList()
 
#Partisapants       
    def _SetPartisapants(self,lst:list):
        self._frm.SetPartisapants(lst=lst)

    def _GetPartisapantsList(self):
        return self._frm.GetPartisapantsList()

#run partisapants
    def _SetRunPartisapants(self,lst:list):
        self._frm.SetRunPartisapants(lst=lst)
        
    def _GetRunPartisapants(self):
        return self._frm.GetRunPartisapants()
#destinaton Path
    def _GetDestinationPath(self):
        return self._frm.destinationPath

############################################################################
############################################################################
############################################################################
        
    def Clear(self):
        self._frm.Clear()
        PA = self._MainDriver.GetAllProjectAreas()
        self._SetProjectArea(PA)




if __name__ == "__main__":
    from THEMADHOOD.Library.AplicationsRepos._4H_Exibits_Juging_Template.GUIs.Main_GUI import MainGUI
    
    gui = MainGUI()
    CE_GUI = gui.FrmCopyPtpsEvalFrm

    class MainDriverTest():
        setings={"name":"N"}
        def __init__(self):
            pass
        def GetEncampmetsWith(self):
            return ["First Encampmet",
                    "Second Encampmet",
                    "Third Encampmet",
                    "Forth Encampmet"]
        def GetAllProjectAreas(self):
            return ["a","b","c","d","e","f"]
        def FilterRecords(self,lst,key,name):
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

    MD =MainDriverTest()

    D = CopyPartisapantEvalDR(GUI=CE_GUI,MainDriver=MD)
    










    


