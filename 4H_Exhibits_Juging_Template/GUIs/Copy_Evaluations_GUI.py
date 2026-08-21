__Program__     = "Copy_Evaluations_GUI"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/8/2025"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""




FG = "white"
BG = "Black"
ACCENT = "Green"

#Imports
from tkinter import filedialog as FD
try:
    from . import EvalSelectPopup_GUI as ESP
except:
    import EvalSelectPopup_GUI as ESP
TK = ESP.TK
MB = ESP.MB

VersionLst = [f"{__Program__}: {__Version__}"]
VersionLst += ESP.VersionLst



class CopyPartisapantEvalForm(TK.Frame):
    destinationPath = None
    _slctAllPtpsBool = False
    
    #def progs
    PrjAreaSlctdPRG = None
    EncmpSlctdPRG = None
    RunPRG = None
    AddPRG = None
    RemovePRG = None
        
    def __init__(self,parent,fg=FG,bg=BG,accent=ACCENT):
        #int self
        TK.Frame.__init__(self,master=parent,bg=BG,height=445,width=1057,
                            
                            highlightbackground = ACCENT,highlightthickness=2,
                            highlightcolor = ACCENT)
        
        _listSettings={"background":BG, "highlightthickness":2,
                       "foreground":FG, "highlightbackground":accent,
                       "highlightcolor":accent,"justify":'left',
                       "borderwidth":0,"selectbackground":FG,
                       "selectforeground":accent,"exportselection":False}

                       #selectmode = 'single',width = 50,"master":self,
        
        #Coll 1
        self._prjAreasLST=[]
        self._prjAreasstr = TK.StringVar(value=self._prjAreasLST)
        self._prjAreas = TK.Listbox(self,selectmode = 'single',width = 50,
                                    listvariable=self._prjAreasstr)
        self._prjAreas.config(_listSettings)
        self._prjAreas.grid(row=1,rowspan=8,column=1,padx=5,pady=5,sticky="ns")
        self._prjAreas.bind('<<ListboxSelect>>', self._PrjAreaSlctd)
        
        #Coll 2
        self._encampmentLST=[]
        self._encmpstr = TK.StringVar(value=self._encampmentLST)
        self._encampment = TK.Listbox(self,width = 50,selectmode = 'single',
                                      height = 5,state = 'disabled',
                                      listvariable=self._encmpstr)
        self._encampment.config(_listSettings)
        self._encampment.grid(row=1,rowspan=4,column=2,padx=5,
                                pady=5,sticky="ns")
        self._encampment.bind('<<ListboxSelect>>', self._EncampmentSlctd)

        self._slctAllPtpsBool = TK.BooleanVar(value=False)
        self._slctAllPtps = TK.Checkbutton(self,bg=bg,fg=fg,selectcolor=accent,
                                           indicatoron = True,
                                           takefocus = True,state = 'disabled',
                                           text = 'Select All Partisapants',
                                           disabledforeground = bg,
                                           variable=self._slctAllPtpsBool,
                                           onvalue=True,offvalue=False,
                                           command=self._SlctAllPtps)
        self._slctAllPtps.grid(row=5,column=2,padx=5,sticky="w")

        self._ptpsLST=[]
        self._ptpsstr = TK.StringVar(value=self._ptpsLST)
        self._ptps = TK.Listbox(self,selectmode = 'multiple',width = 50,
                                state = 'disabled',listvariable=self._ptpsstr)
        self._ptps.config(_listSettings)
        self._ptps.grid(row=6,column=2,rowspan=3,padx=5,pady=5,sticky="ns")
        self._ptps.bind('<<ListboxSelect>>', self._PtpsSlctd)

        #Coll 3&4 Top
        TK.Button(self,text = 'Clear Form',bg='red',fg=BG,
                  command = self.Clear).grid(row=1,column=4,
                                             padx=5,pady=5,sticky="e")
        
        TK.Label(self,text = 'Destination Path:',bg=BG,
                 fg=FG).grid(row=1,column=3,padx=5,pady=5,
                             sticky="w")

        self._destPath = TK.Label(self,text = str(self.destinationPath),
                                  bg=BG,fg=FG,height = 2,wraplength=400)
        self._destPath.grid(row=2,column=3,columnspan=2,padx=5,pady=1,
                           sticky="we")

        self._setDest = TK.Button(self,text = 'set destination path',bg=accent,
                                 fg=BG,command = self.SetDest)
        self._setDest.grid(row=3,column=3,columnspan=2,padx=5,pady=1,sticky="we")

        #Coll 3 Bottom 
        self._addToLst = TK.Button(self,text = 'Add to list \n>>', bg=accent,
                                   fg=BG,command = self._Add,state = 'disabled',
                                   disabledforeground = accent)
        self._addToLst.grid(row=6,column=3,padx=5,pady=5,sticky="we")

        self._removeFrmLst = TK.Button(self,text = 'remove from list \n<<',
                                       bg=ACCENT,fg=BG,command = self._Remove,
                                       state = 'disabled',
                                       disabledforeground = accent)
        self._removeFrmLst.grid(row=7,column=3,padx=5,pady=5,sticky="we")

        #Coll 4 Bottom
        self._runLstLST=[]
        self._runLststr = TK.StringVar(value=self._runLstLST)
        self._runLst = TK.Listbox(self,selectmode = 'multiple',
                                  height = 16, width = 50,state = 'disabled',
                                  listvariable=self._runLststr)
        self._runLst.config(_listSettings)
        self._runLst.grid(row=6,column=4,rowspan=2,padx=5,pady=5)
        
        self._run = TK.Button(self,text = 'Run',bg=accent,fg=fg,command = self._Run,
                        state = 'disabled',disabledforeground = accent)
        self._run.grid(row=8,column=4,padx=5,pady=5,sticky="we")

        #lock sizes
        self.pack_propagate(False)
        self.grid_propagate(False)
        self._destPath.grid_propagate(False)
        self.update()


############################################################################
########################## Location forget #################################
############################################################################
    def pack_forget(self,**args):
        TK.Frame.pack_forget(self,**args)
        self.Clear()
    def grid_forget(self,**args):
        TK.Frame.grid_forget(self,**args)
        self.Clear()
    def place_forget(self,**args):
        TK.Frame.place_forget(self,**args)
        self.Clear()

############################################################################
########################## Lst Item Selected ###############################
############################################################################
    def _PrjAreaSlctd(self,event=None):
        if self.PrjAreaSlctdPRG == None:
            MB.showwarning('warning','no project area program set')
            return
        self.PrjAreaSlctdPRG()
        
        self._encampment.config(state = 'normal')
        self._encampment.selection_clear(0, TK.END)

        self._slctAllPtps.config(state = 'disabled')
        self._slctAllPtpsBool.set(False)
        self._ptps.config(state = 'disabled')
        self._ptps.selection_clear(0, TK.END)
        self.SetPartisapants([])
        
        self._addToLst.config(state = 'disabled')
        
        self.update()

    def GetSelectedPrjArea(self):
        return self._prjAreas.get(self._prjAreas.curselection()[0])
        
    def _EncampmentSlctd(self,event=None):
        if self.EncmpSlctdPRG == None:
            MB.showwarning('warning','no Encmpment selected program set')
            return
        self.EncmpSlctdPRG()
        self._slctAllPtpsBool.set(False)

        if self._ptpsLST > []:
            self._slctAllPtps.config(state = 'normal')
            self._ptps.config(state = 'normal')
            self._addToLst.config(state = 'normal')
        else:
            self._slctAllPtps.config(state = 'disabled')
            self._ptps.config(state = 'disabled')
            self._addToLst.config(state = 'disabled')
            
        
        self.update()

    def GetSelectedEncampment(self):
        return self._encampment.get(self._encampment.curselection()[0])

    def _PtpsSlctd(self,event=None):
        comp = self._ptpsLST.copy()
        for i in self._ptps.curselection():
            try:
                comp.remove(self._ptps.get(i))
            except:
                pass
        if comp == []:
            self._slctAllPtpsBool.set(True)
        else:
            self._slctAllPtpsBool.set(False)
        
        self.update()

    def _SlctAllPtps(self):
        if self._slctAllPtpsBool.get():
            self._ptps.select_set(0, TK.END)
        else:
            self._ptps.selection_clear(0, TK.END)
        self.update()

    def GetSelectedPartisapants(self):
        retar = []
        for i in self._ptps.curselection():
            retar.append(self._ptps.get(i))
        return retar

    def GetSelectedPartisapantsToRun(self):
        retar = []
        for i in self._runLst.curselection():
            retar.append(self._runLst.get(i))
        return retar

############################################################################
########################## Move partisapant ################################
############################################################################
    def _Add(self):
        if self.AddPRG == None:
            MB.showwarning('warning','no Add program set')
            return
        
        self.AddPRG()
        self._ptps.selection_clear(0, TK.END)
        self._slctAllPtpsBool.set(False)

        if self._runLstLST == []:
            self._runLst.config(state = 'disabled')
            self._run.config(state = 'disabled')
            self._removeFrmLst.config(state = 'disabled')
        else:
            self._runLst.config(state = 'normal')
            self._run.config(state = 'normal')
            self._removeFrmLst.config(state = 'normal')

        if self._ptpsLST > []:
            self._slctAllPtps.config(state = 'normal')
            self._ptps.config(state = 'normal')
            self._addToLst.config(state = 'normal')
        else:
            self._slctAllPtps.config(state = 'disabled')
            self._ptps.config(state = 'disabled')
            self._addToLst.config(state = 'disabled')

        self.update()
        
    def _Remove(self):
        if self.RemovePRG == None:
            MB.showwarning('warning','no Remove program set')
            return

        self.RemovePRG()
        self._runLst.selection_clear(0, TK.END)

        if self._runLstLST == []:
            self._runLst.config(state = 'disabled')
            self._run.config(state = 'disabled')
            self._removeFrmLst.config(state = 'disabled')
        else:
            self._runLst.config(state = 'normal')
            self._run.config(state = 'normal')
            self._removeFrmLst.config(state = 'normal')

        if self._ptpsLST > []:
            self._slctAllPtps.config(state = 'normal')
            self._ptps.config(state = 'normal')
            self._addToLst.config(state = 'normal')
        else:
            self._slctAllPtps.config(state = 'disabled')
            self._ptps.config(state = 'disabled')
            self._addToLst.config(state = 'disabled')

        self.update()

############################################################################
############################ set/Get lists #################################
############################################################################
#ProjectArea
    def SetProjectArea(self,lst:list):
        self._prjAreasLST = lst
        self._prjAreasstr.set(self._prjAreasLST)
        
    def GetProjectAreaList(self):
        return self._prjAreasLST
        
#encampmen
    def SetEncampment(self,lst:list):
        self._encampmentLST = lst
        self._encmpstr.set(self._encampmentLST)
        
    def GetEncampmentList(self):
        return self._encampmentLST
 
#Partisapants       
    def SetPartisapants(self,lst:list):
        self._ptpsLST = lst
        self._ptpsstr.set(self._ptpsLST)

    def GetPartisapantsList(self):
        return self._ptpsLST

#run partisapants
    def SetRunPartisapants(self,lst:list):
        self._runLstLST = lst
        self._runLststr.set(self._runLstLST)
        
    def GetRunPartisapants(self):
        return self._runLstLST

############################################################################
############################################################################
############################################################################
        
    def Clear(self):
        #Coll 1
        self._prjAreas.selection_clear(0, TK.END)

        #Coll 2
        self._encampment.config(state = 'disabled')
        self._encampment.selection_clear(0, TK.END)
        self.SetEncampment([])

        self._slctAllPtps.config(state = 'disabled')
        self._slctAllPtpsBool.set(False)
        self._ptps.config(state = 'disabled')
        self._ptps.selection_clear(0, TK.END)
        self.SetPartisapants([])

        #Coll 3&4 Top
        self.destinationPath = None
        self._destPath.config(text = str(self.destinationPath))

        #Coll 3 Bottom
        self._addToLst.config(state = 'disabled')
        self._removeFrmLst.config(state = 'disabled')

        #Coll 4 Bottom
        self._runLst.config(state = 'disabled')
        self._runLst.selection_clear(0, TK.END)
        self.SetRunPartisapants([])
        self._run.config(state = 'disabled')
              
        self.update()

        
    def SetDest(self):
        path = FD.askdirectory()
        if path == "" or path == None:
            return
        self.destinationPath = path
        self._destPath.config(text = str(self.destinationPath))
        self.update()

    def _Run(self):
        if self.destinationPath == None:#check path
            MB.showwarning('warning','Please set destinaon path')
        elif self._runLstLST == []:#check list of partisapants to run
            MB.showwarning('warning','No Partisapants in list')
        elif self.RunPRG == None:#check for run program
            MB.showwarning('warning','No Program to run')
        elif self.RunPRG != None:
            try:
                self.RunPRG()
                MB.showinfo('info','operaton complete')
                self.Clear()
            except:
                MB.showerror('error','Failed to create evaluation forms')
                raise




if __name__ == "__main__":
    root = TK.Tk()
    frm = copyPartisapantEvalForm(root)

    frm.pack()
    










    


