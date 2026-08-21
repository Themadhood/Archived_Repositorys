__Program__     = "Server"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/28/2025"
__Version__     = "0.0.1"
__Time__        = "0000:00:00: 02:26:00"
__Update__      = ""
__Info__        = ""
TestModual      = []

#

print(__Program__,"Tests")

#Imports
import Error
import socket
import threading

#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}: {__Time__}"]
VersionLst += Error.VersionLst

#if importing with *
#VersionLst += [f"{__Program__}: {__version__}: {__Time__}"]

HOSTNAME = socket.gethostname()
IPADDRESS = socket.gethostbyname(HOSTNAME)
END = "EOT"
 
print("Your Computer Name is:" + HOSTNAME)
print("Your Computer IP Address is:" + IPADDRESS)

class ServerAPI:
    IPADDRESS = IPADDRESS
    PORT = 54250
    Running = False


    
    def __init__(self,error=False):
        self._Error = error
        self._conectedClients = {}
        self._Server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)





    def Start(self):
        try:
            if not self.Running:
                thred = threading.Thread(target=self._ServerRunning)
                thred.start()
                print("Server Running")
                self.Running = True
            else:
                print("Server alredy Running")
        except Exception as e:
            pass

    def Stop(self):
        for name,client in self._conectedClients.items():
            client.close()

        self._Server.close()


            
    def _ServerRunning(self):
        st = Error.time.time()
        Error.Log(f"Starting server","Log.txt")

        #set presetts
        try:
            self._Server.bind((self.IPADDRESS, self.PORT))
            self._Server.listen()
        except Exception as e:
            pass

        #server running
        while True:
            try:
                # Accept a client connection
                conn, addr = self._Server.accept()
                
                #setup new conection
                args = {"connection":conn,"clientAddress":addr}
                self._conectedClients.update({addr:conn})
                thread = threading.Thread(target=self._ClientHandeler,
                                          kwargs=args)

                #start new conection thread
                thread.start()
            except Exception as e:
                pass

        self.Running = False
        Error.Log(f"Server Total Runtime: {Error.LenTime(st)}","Log.txt")




    
    def _ClientHandeler(self,connection,clientAddress):
        st = Error.time.time()
        Error.Log(f"New client Conected at {clientAddress}","Log.txt")
        
        #add new client connected
        connection.send(f"Conected".encode())
        
        while True:
            try:
                responce = connection.recv(10000)  # Receive data from the client
                #Terminate the connection if no data is received
                if not responce:
                    break
                self._ClientResponce(responce = responce,
                                     clientAddress = clientAddress)
            except ConnectionResetError:
                print(f"Client {clientAddress} has disconnected.")
                break
            except Exception as e:
                pass
        
        #remove client no longer connected
        connection.close()
        self._conectedClients.pop(clientAddress)
        
        Error.Log(f"Client {clientAddress} Conection Time: {Error.LenTime(st)}","Log.txt")


    def ClientResponce(self,responce,clientAddress):
        decoded = responce.decode()
        
        print(f"{clientAddress} sayes {decoded}")
        self._SendAll(msg=decoded,exception=clientAddress)
        
        return clientAddress,decoded


    def SendAll(self,msg,exception=None):
        encoded = msg.encode()
        for name,client in self._conectedClients.items():
            if name != exception:
                client.sendall(encoded)


    def SendOne(self,msg,clientAddress):
        encoded = msg.encode()
        self._conectedClients[clientAddress].sendall(encoded)









##############################################################################
##############################################################################
"""if __name__ == '__main__': 
     
    fileno = 0
    idx = 0
    for conn in connections: 
        # Receiving File Data 
        idx += 1
        data = conn[0].recv(1024).decode() 
  
        if not data: 
            continue
    # Creating a new file at server end and writing the data 
        filename = 'output'+str(fileno)+'.txt'
        fileno = fileno+1
        fo = open(filename, "w") 
        while data: 
            if not data: 
                break
            else: 
                fo.write(data) 
                data = conn[0].recv(1024).decode() 
  
        print() 
        print('Receiving file from client', idx) 
        print() 
        print('Received successfully! New filename is:', filename) 
        fo.close() 
    # Closing all Connections 
    for conn in connections: 
        conn[0].close()"""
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

    S = ServerAPI(error=True)
    S.Start()
















