__Program__     = "TemplateDeffs"    
__Programer__   = "Themadhood Pequot"
__Date__        = "9/12/2024"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""



#imports
import shutil,os

#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}"]

SUBEXCEPTION = ["Fashion Revue"]
EVAL_BREAKDOWN_EXCLUTION = ["and","And","&"]
EVAL_JOINERS = [" ","-","- "," -"," - ","_","_ "," _"," _ "]


def GetTemplatePath(self,projectArea,projectAreaDivision):
    #get eval dir
    if self._settings["Evaluations Directory"] == None:
        path = self.AskTeplateFilePath()
        self.UpdateSettings(key="Evaluations Directory",newValue = path)

    evlalPathsLst = os.listdir(self._settings["Evaluations Directory"])

    #removeGrade
    try:
        index = projectAreaDivision.index(" - Grades")
    except:
        index = projectAreaDivision.index(" Grades")
    projectAreaDivision = projectAreaDivision[:index]
    for e in SUBEXCEPTION:
        if e in projectAreaDivision:
            projectAreaDivision = e
            break

    #filter evals by project class
    resalts = self.FilterEvals(lst=evlalPathsLst,criteria=projectArea)

    
    if len(resalts) > 1: #filter sub class        
        subResalts = self.FilterEvals(lst=resalts,criteria=projectAreaDivision)

    
        if len(subResalts) > 1:
            joinResalts = []
            #search resalts with projectArea and projectAreaDivision
            if projectArea != projectAreaDivision:
                for joiner in EVAL_JOINERS:
                    padName = f"{projectArea}{joiner}{projectAreaDivision}"
                    joinerResalts = self.Search(lstOfStr=subResalts,text1=padName)
                    #prevent duplicats
                    while joinerResalts > []:
                        resalt = joinerResalts.pop()
                        if resalt not in joinResalts:
                            joinResalts.append(resalt)

            else: #if projectArea and projectAreaDivision ar the same
                exFinder = []
                #remove project Area
                for r in subResalts:
                    exFinder.append(r.replace(projectArea,""))
                #find the extention
                extention = ""
                for ex in exFinder:
                    inc = 0
                    #cheks each sub string in list
                    for st in exFinder:
                        if ex in st:
                            inc += 1
                        else:
                            break
                    #if sub string in all then it is the extention
                    if inc == len(exFinder):
                        joinResalts.append(f"{projectArea}{ex}")
                        break
                
                


            if len(joinResalts) == 1:
                return joinResalts[0]

            return self.SelectEvalPop(reason = "multiple project area division evaluations found",
                                              prj = f"{projectArea} - {projectAreaDivision}",
                                              evals = evlalPathsLst,
                                              prjArea = resalts,
                                              subClas = subResalts)
            
        elif len(subResalts) == 1:
            return subResalts[0]
        
        else:
            FNResalt = self.SelectEvalPop(reason = "no project area division found",
                               prj = f"{projectArea} - {projectAreaDivision}",
                               evals = evlalPathsLst,
                               prjArea = resalts,
                               subClas = [])





    elif len(resalts) == 1:
        return resalts[0]
    
    else:
        FNResalt = self.SelectEvalPop(reason = "no Project Area Evaluations were found",
                           prj = f"{projectArea} - {projectAreaDivision}",
                           evals = evlalPathsLst,
                           prjArea = [],
                           subClas = [])
    if FNResalt != None:
        return FNResalt

    return ""

def FilterEvals(self,lst,criteria):
    resalts = self.Search(lstOfStr=lst,text1=criteria)

    if len(resalts) == 0:
        criteria = criteria.split()
        for c in criteria:
            if c not in EVAL_BREAKDOWN_EXCLUTION:
                subresalts = self.Search(lstOfStr=lst,text1=c)
                #prevent duplicats
                while subresalts > []:
                    val = subresalts.pop()
                    if val not in resalts:
                        resalts.append(val)
            
            
    return resalts



def CloneTemplate(self,templatePath,destinationPath):
    evaluationPath = shutil.copy(templatePath, destinationPath)
    return evaluationPath



def RenameEvaluation(self,evaluationPath,newName):

    if os.path.exists(evaluationPath):
        #get file path ane file extention
        filePath,fileExtention = os.path.splitext(evaluationPath)
        #get file Name
        baseName = os.path.basename(evaluationPath)
        #remove file name from file path
        filePath = evaluationPath.replace(baseName,"")
        #rename file
        print("\nif file exists show warning\n")
        try:
            os.rename(evaluationPath, f'{filePath}{newName}{fileExtention}')
        except:
            print(f"{filePath}{newName}{fileExtention} alredy egsists\n")



def CloneXTemplates(self,records,DestinationPath):
    keys = list(self._settings)
    
    
    for record in records:
        projectArea = record[self._settings["Project Area"]]
        projectAreaDivision = record[self._settings["Sub Class"]]
        exibiterName = record[self._settings["Name"]]
        county = record[self._settings["County"]]

        templatePath = self.GetTemplatePath(projectArea,projectAreaDivision)
        if templatePath != "":
            templatePath = f"{self._settings['Evaluations Directory']}/{templatePath}"
            evaluationPath = self.CloneTemplate(templatePath,DestinationPath)
            newName = self.EvaluatonNameFormat(record=record)
            self.RenameEvaluation(evaluationPath=evaluationPath,newName=newName)

def EvaluatonNameFormat(self,record):
    return self.EntryRecordDefs.EvaluatonNameFormat(record=record)












