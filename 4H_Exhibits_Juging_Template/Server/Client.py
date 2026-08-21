__Program__     = "Client"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/28/2025"
__Version__     = "0.0.1"
__Time__        = "0000:00:00: 01:40:00"
__Update__      = ""
__Info__        = ""
TestModual      = []

#

print(__Program__,"Tests")

#Imports
import Error
import socket


#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}: {__Time__}"]
VersionLst += Error.VersionLst

#if importing with *
#VersionLst += [f"{__Program__}: {__version__}: {__Time__}"]

END = "EOT"

class ClientAPI:
    PORT = 54250

    def __init__(self,hostIP,error=False):
        self._Error = error
        self.HOST = hostIP
        self._Client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def Start(self):
        st = Error.time.time()
        Error.Log(f"Starting server","Log.txt")
        try:
            self._Client.connect((self.HOST, self.PORT))
        except Exception as e:
            pass
        while True:
            try:
                responce = self._Client.recv(10000)
                self.ServerResponce(responce = responce)
            except Exception as e:
                pass

        Error.Log(f"Server conection time: {Error.LenTime(st)}","Log.txt")

    def Stop(self):
        self._Client.close()

    def ServerResponce(self,responce):
        decode = responce.decode()
        return decode

    def Send(self,msg):
        encoded = msg.encode()
        self._Client.sendall(encoded)


##############################################################################
##############################################################################
"""
# Creating Client Socket 
if __name__ == '__main__': 
    host = '127.0.0.1'
    port = 8080
  
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
# Connecting with Server 
    sock.connect((host, port)) 
  
    while True: 
  
        filename = input('Input filename you want to send: ') 
        try: 
           # Reading file and sending data to server 
            fi = open(filename, "r") 
            data = fi.read() 
            if not data: 
                break
            while data: 
                sock.send(str(data).encode()) 
                data = fi.read() 
            # File is closed after data is sent 
            fi.close() 
  
        except IOError: 
            print('You entered an invalid filename! Please enter a valid name')
""" 

##############################################################################
##############################################################################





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

    C1 = ClientAPI(hostIP='172.31.99.171',error=True)

    C1.Start()














