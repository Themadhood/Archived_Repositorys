__Program__     = "EntryRecordManipulate"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/9/2025"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""

VersionLst = [f"{__Program__}: {__Version__}"]

KEYS = {"ProjectArea":None,
        "PA":None,
        "ProjectAreaSubClass":None,
        "Division":None,
        "Name":None,
        "N":None,
        "Encampment":None,
        "E":None,
        "County":None,
        "C":None,
        "ID":None}

class EntRecManipulate:
    Records = None
    ProjectAreas = None
    Encampments = None
    Keys = KEYS
    
    def __init__(self):
        pass
        
#########################################################################        
################################## Get ##################################        
#########################################################################
    def FilterRecords(self,records,key,name):
        key_ = self.Keys[key]
        retar = records.copy()
        for r in records:
            if key == "Encampment" or key == "E":
                if "Encampment" not in r[key_] or "encampment" not in r[key_]:
                    name = name.strip("Encampment ")
                    name = name.strip("encampment ")
            if r[key_] != name or r[key_] == None:
                try:
                    retar.remove(r)
                except:
                    pass
        return retar

    def GetAllProjectAreas(self):
        #saftys
        if self.ProjectAreas == None:
            if self.Records == None:
                return []
            #get all project areas used
            self.ProjectAreas = []
            for r in self.Records:
                pa = r[self.Keys["PA"]]
                if type(pa) == str:
                    if pa not in self.ProjectAreas:
                        self.ProjectAreas.append(pa)

        return self.ProjectAreas

    def GetEncampments(self):
        #saftys
        if self.Encampments == None:
            if self.Records == None:
                return []
            #get all Encampments used
            self.Encampments = []
            for r in self.Records:
                enc = r[self.Keys["Encampment"]]
                if type(enc) == str:
                    if "Encampment" not in enc or "encampment" not in enc:
                        enc = "Encampment " + enc
                    if enc not in self.Encampments:
                        self.Encampments.append(enc)

        return self.Encampments
        
    
        
#########################################################################        
################################ Set Keys ###############################        
#########################################################################
    def SetKeys(self,Settings):
        self.SetEncampmentKey(key=Settings["Encampment"])
        self.SetNameKey(key=Settings["Name"])
        self.SetProjectAreaKey(key=Settings["Project Area"])
        self.SetSubClassKey(key=Settings["Sub Class"])
        self.SetCountyKey(key=Settings["County"])
        self.SetIDKey(key=Settings["ID"])
        
    def SetEncampmentKey(self,key):
        self.Keys["Encampment"] = key
        self.Keys["E"] = key

    def SetNameKey(self,key):
        self.Keys["Name"] = key
        self.Keys["N"] = key

    def SetProjectAreaKey(self,key):
        self.Keys["ProjectArea"] = key
        self.Keys["PA"] = key

    def SetSubClassKey(self,key):
        self.Keys["ProjectAreaSubClass"] = key
        self.Keys["Division"] = key

    def SetCountyKey(self,key):
        self.Keys["County"] = key
        self.Keys["C"] = key

    def SetIDKey(self,key):
        self.Keys["ID"] = key
    
        
#########################################################################        
################################# random ################################        
#########################################################################
    def GetRecordID(self,record):
        if type(record) == list:
            retar = []
            for r in record:
                try:
                    ID = self.GetRecordID(r)
                    retar.append(ID)
                except:
                    pass
            return retar

        ID = int(record[self.Keys["ID"]])
        name = record[self.Keys["Name"]]

        return f"{ID} {name}"

    
    def GetRecordsUsingID(self,ID):
        if type(ID) == list:
            retar = []
            for r in ID:
                record = self.GetRecordsUsingID(r)
                retar.append(record)
            return retar

        index = ID.index(" ")
        recordID = int(ID[:index])

        #use id to find record
        for record in self.Records:
            if record[self.Keys["ID"]] != None:
                #print(int(record[self.Keys["ID"]]),recordID,int(record[self.Keys["ID"]]) == recordID)
                if int(record[self.Keys["ID"]]) == recordID:
                    break
        

        return record

        
    def EvaluatonNameFormat(self,record):
        if type(record) == list:
            retar = []
            for r in record:
                ID = self.EvaluatonNameFormat(r)
                retar.append(ID)
            return retar

        #get values
        projectArea = record[self.Keys["ProjectArea"]]
        division = record[self.Keys["Division"]]
        county = record[self.Keys["County"]]
        name = record[self.Keys["Name"]]
        
        newName = f"{projectArea} - {division} - {name} - {county}"
        
        return newName

    def SetRecords(self,records):
        self.Records = records




#run from this py
if __name__ == "__main__":
    'Error.VersionRecordsLog(pyName=__Program__,msg=VersionLst)'
    Main()
















