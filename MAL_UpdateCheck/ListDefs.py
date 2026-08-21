__Program__     = "MAL_UpdateCheck.ListDefs"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/24/2025"
__Version__     = "0.0.1"
__Time__        = "0000:00:00: 01:46:00"
__Update__      = ""
__Info__        = ""
TestModual      = []

#

print(__Program__,"Tests")

#Imports
import Error

#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}: {__Time__}"]
VersionLst += Error.VersionLst


MALURL = "https://myanimelist.net/anime/"



def FilterStreem(self):
    malList = self.OpenMalList(ask=False,setlst=False)
    if malList != None and self.streemList != None:
        #watch status
        for stat,statlst in malList.items():
            if stat in self.streemList:
                
                self._FillterLists(lst=self.streemList[stat],filterlst=statlst)


def FilterMal(self):
    srteemlst = self.OpenSteemlst(ask=False,setlst=False)
    if self.malList != None and srteemlst != None:
        #watch status
        for stat,statlst in srteemlst.items():
            if stat in self.malList:
                
                self._FillterLists(lst=self.malList[stat],filterlst=statlst)


def FillterLists_(self,lst,filterlst):
    for filterName,filterID in filterlst.items():
        filterID = self.IDStrip(filterID)

        for name,ID in lst.items():
            ID = self.IDStrip(ID)
            
            if ID == filterID:
                lst.pop(name)
                break
                            
                    

                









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

    













