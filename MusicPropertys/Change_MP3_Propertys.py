__Program__     = "Change_MP3_Propertys"    
__Programer__   = "Themadhood Pequot"
__Date__        = "3/20/2025"
__Version__     = "0.0.1"
__Time__        = "0000:00:00: 01:47:00"
__ErrorTab__    = "Small Apps"
__Update__      = ""
__Info__        = ""
TestModual      = []

print(__Program__,"Tests")

#Imports
import Error
os = Error.os
import sys
from mutagen.easyid3 import EasyID3

#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}: {__Time__}"]
VersionLst += Error.VersionLst

#if importing with *
#VersionLst += [f"{__Program__}: {__version__}: {__Time__}"]

Genras = ["nightcore", "nordic", "irish", "celtic"]


class Change_MP3_Propertys:
    audioFile = None
    fileName = ""
    def __init__(self,error=False):
        self._Error = error
        
    
    def CheckForArtist(self):
        try:
            #Read the contributing artist
            artist = self.audioFile.get("artist", ["Unknown Artist"])[0]
            
            #Extract potential artist from filename (before first '-')
            potential_artist = self.fileName.split("-", 1)[0].strip()
            
            #Check if potential artist is already listed
            artist_list = artist.split("; ")
            if potential_artist and potential_artist not in artist_list:
                artist_list.append(potential_artist)
                self.audioFile["artist"] = artist_list

            # Save changes
            self.audioFile.save()
        except Exception as e:
            if self._Error:
                raise
            Error.UploadError([__Program__,__Version__,"Change_MP3_Propertys",
                               "CheckForArtist",f"Error prossesing Artist",e],
                              __ErrorTab__)
                    
    
    def CheckForGenre(self):
        try:
            # Update genre if filename contains keywords
            genrelst = self.audioFile.get("genre", [""])[0]

            for genre in Genras: #check all genras
                if genre in self.fileName.lower():  #check for genre
                    if genre not in genrelst.lower():  #if genre not in genre meda
                        genrelst = genrelst + f"; {genre}" #if genrelst else genre
                        self.audioFile["genre"] = genrelst

            # Save changes       
            self.audioFile.save()
        except Exception as e:
            if self._Error:
                raise
            Error.UploadError([__Program__,__Version__,"Change_MP3_Propertys",
                               "CheckForGenre",f"Error prossesing Genre",e],
                              __ErrorTab__)


    def Run(self,filePath):
        #if given a list of files
        if type(filePath) == list:
            st = Error.time.time()
            for path in filePath:
                self.Run(filePath=path)

            
            Error.Log(f"mp3 list propertys update runtime: {Error.LenTime(st)}",
                      "Log.txt")

        #run if is existing .mp3 file
        elif os.path.isfile(filePath) and filePath.lower().endswith(".mp3"):
            try:
                # Load MP3 file metadata
                self.audioFile = EasyID3(filePath)
                
                # Extract filename without extension
                self.fileName = os.path.basename(filePath).rsplit(".", 1)[0]
                
                # Update the title to match the filename
                self.audioFile["title"] = self.fileName
                
                self.CheckForArtist()
                
                self.CheckForGenre()
                
                # Save changes
                self.audioFile.save()
            except Exception as e:
                if self._Error:
                    raise
                Error.UploadError([__Program__,__Version__,
                                   "Change_MP3_Propertys","CheckForGenre",
                                   f"Error prossesing Genre",e],
                                  __ErrorTab__)





"""
Error.LogError("")#included in upload Error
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

    mp3_file = "D:/Python3_12_0/Lib/THEMADHOOD/Library/Aplications/\
MusicPropertys-main/New folder/Beep tone - nordic nightcore.mp3"

    mp3 = Change_MP3_Propertys(error=True)

    mp3.Run(filePath = mp3_file)















