__Program__     = "MAL_UpdateCheck.XML_Translation"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/24/2025"
__Version__     = "0.0.1"
__Time__        = "0000:00:00: 02:07:00"
__Update__      = ""
__Info__        = ""
TestModual      = []



print(__Program__,"Tests")

#Imports
import json
import Error


#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}: {__Time__}"]
VersionLst += Error.VersionLst

#if importing with *
#VersionLst += [f"{__Program__}: {__version__}: {__Time__}"]


def StreemMAL(self,fileContents:str):
    try:
        fileContents = json.loads(fileContents)

        watchStats = {}
        while len(fileContents) > len({}):
            status,lst  = fileContents.popitem()
            nlst = {}
            for record in lst:
                nlst.update({record["name"]:record["mal"]})

            if status.capitalize() == "Planning":
                status = 'Plan to watch'
            watchStats.update({status.capitalize():nlst})
            
        
        """#remove list
        fileContents = fileContents.replace("<list>\n  ","")
        fileContents = fileContents.replace("</list>","")

        #split in to folders
        fileContents = fileContents.split("  <folder>\n    <name>")

        print(fileContents)

        watchStats = {}
        while fileContents > []:
            poped = fileContents.pop()
            name,lst = poped.split("</name>\n    <data>\n      <item>\n        <name>")
            name = name.replace("<?xml version=\"1.0\"?>\n<folder>\n    <name>","")
            lst = lst.replace("</link>\n      </item>\n    </data>\n  </folder>","")
            lst = lst.split("</link>\n      </item>\n      <item>\n        <name>")
            
            #format anime record
            animeLst = {}
            while lst > []:
                anime = lst.pop(0)
                animeName,animeLink = anime.split("</name>\n        <link>")
                animeLst.update({animeName:animeLink})

            watchStats.update({name.capitalize():animeLst})"""

        return watchStats
    except Exception as e:
        if self._Error:
            raise
        Error.UploadError([__Program__,__Version__,"class","def",
                           f"mesage",e],"Small Apps")



    
def MAL_MAL(self,fileContents:str):
    try:
        #split in to anime records
        lst = fileContents.split("<anime>")

        #remove user info
        lst.pop(0)

        watchStats = {}
        while lst > []:
            anime = lst.pop()
            
            #index
            animeIDIndexA = anime.index("<series_animedb_id>")
            animeNameIndexA = anime.index("<series_title><![CDATA[")
            animeStatusIndexA = anime.index("<my_status>")
            
            animeIDIndexB = anime.index("</series_animedb_id>")
            animeNameIndexB = anime.index("]]></series_title>")
            animeStatusIndexB = anime.index("</my_status>")
            
            animeID = anime[animeIDIndexA + 19:animeIDIndexB]
            animeName = anime[animeNameIndexA + 23:animeNameIndexB]
            animeStatus = anime[animeStatusIndexA + 11:animeStatusIndexB]
            animeStatus = animeStatus.capitalize()

            #print(animeID,animeStatus,"\t",animeName)

            #check if stat in watch stat
            if not animeStatus in watchStats:
                watchStats.update({animeStatus:{}})

            #update lists
            anime = {animeName:animeID}
            watchStats[animeStatus].update(anime)

        return watchStats
    except Exception as e:
        if self._Error:
            raise
        Error.UploadError([__Program__,__Version__,"class","def",
                           f"mesage",e],"Small Apps")



"""
st = Error.time.time()
Error.LenTime(st)
Error.Log(f"","Log.txt")
"""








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

   
















