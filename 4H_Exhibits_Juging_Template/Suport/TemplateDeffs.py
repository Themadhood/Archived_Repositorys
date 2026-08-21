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



def GetTemplatePath(self,projectClass,projectSubClass):
    #get eval dir
    if self._settings["Evaluations Directory"] == None:
        path = self.AskTeplateFilePath()
        self.UpdateSettings(key="Evaluations Directory",newValue = path)

    evlalPathsLst = os.listdir(self._settings["Evaluations Directory"])

    #removeGrade
    index = projectSubClass.index(" - Grades")
    projectSubClass = projectSubClass[:index]

    #findmatch str
    resalts = self.Search(lstOfStr=evlalPathsLst,text1=projectSubClass)
    
    if len(resalts) > 1:
        print("GetTemplatePath multiple sub paths")
    elif len(resalts) == 1:
        return resalts[0]
    return ""
    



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
        os.rename(evaluationPath, f'{filePath}{newName}{fileExtention}')



def CloneXTemplates(self,records,DestinationPath):
    keys = list(self._settings)
    
    
    for record in records:
        projectClass = record[self._settings["Project Area"]]
        projectSubClass = record[self._settings["Sub Class"]]
        exibiterName = record[self._settings["Name"]]
        county = record[self._settings["County"]]

        templatePath = self.GetTemplatePath(projectClass,projectSubClass)
        if templatePath != "":
            templatePath = f"{self._settings['Evaluations Directory']}/{templatePath}"
            evaluationPath = self.CloneTemplate(templatePath,DestinationPath)
            newName = self.EvaluatonNameFormat(record=record)
            self.RenameEvaluation(evaluationPath=evaluationPath,newName=newName)

def EvaluatonNameFormat(self,record):
    return self.EntryRecordDefs.EvaluatonNameFormat(record=record)












