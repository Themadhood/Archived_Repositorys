__Program__     = "EvalSelectPopup_GUI"    
__Programer__   = "Themadhood Pequot"
__Date__        = "1/14/2025"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""



#presets
FG = "white"
BG = "Black"
ACCENT = "Green"

#Imports
from tkinter import messagebox as MB
import tkinter as TK


#compile PYsInfo
VersionLst = [f"{__Program__}: {__Version__}"]

class EvalSelectPopups(TK.Toplevel):
    currLst = 0
    def __init__(self,parent,bg=BG,fg=FG,accent = ACCENT,**args):
        TK.Toplevel.__init__(self,master=parent,bg=bg,highlightthickness=2,
                            highlightbackground = accent,
                            highlightcolor = accent,**args)
        self.withdraw()#hide

        self.title('Select Evaluation form')
        self.geometry('560x260+340+285')
        self.protocol("WM_DELETE_WINDOW", self.Close)
        

        #col 1
        self.reason = TK.Label(self, text = "reason",bg=BG,
                 fg=FG,width = 27,wraplength=190)
        self.reason.grid(row=1,column=0,padx=5)
        
        self.ID = TK.Label(self, text = "prj",bg=BG,
                 fg=FG,width = 27,wraplength=190)
        self.ID.grid(row=2,column=0,padx=5)


        #col 2
        self._lstid = TK.Label(self, text = 'lidt id',bg=BG,
                 fg=FG)
        self._lstid.grid(row=0,column=1)

        self.lstids = ["All Evaluations","Closest Project Areas",
                 "Closest Project Area Division"]
        self.lsts = {"All Evaluations":[],"Closest Project Areas":[],
                     "Closest Project Area Division":[]}
        self._dsplyEvalsLst=[]
        self._evalsstr = TK.StringVar(value=self._dsplyEvalsLst)
        self._Evals = TK.Listbox(self,width = 40,selectmode = 'single',
                           height = 14,listvariable=self._evalsstr,
                           background=BG, highlightthickness=2,
                           foreground=FG, highlightbackground=accent,
                           highlightcolor=accent,justify='left',
                           borderwidth=0,selectbackground=FG,
                           selectforeground=accent,exportselection=False)
        self._Evals.grid(row=1,rowspan=2,column=1,padx=5)
        self._Evals.bind('<<ListboxSelect>>', self._EvalSlctd)


        #col 3
        self.selectbtn = TK.Button(self,takefocus = True, text = 'Select',
                                   bg=accent,fg=BG,state = 'disabled',
                                   command = self._Select)
        self.selectbtn.grid(row=1,column=2,
                                                                padx=5)

        TK.Button(self,takefocus = True, text = 'More Options',bg=accent,
                  fg=BG,command = self._ChangeLst).grid(row=2,column=2,padx=5)


        
        

    def Run(self,reason,prj,evals,prjArea,subClas):
        #set lbls
        self.reason.config(text=reason)
        self.ID.config(text=prj)
        
        #set lists
        self.lsts["All Evaluations"] = evals
        self.lsts["Closest Project Areas"] = prjArea
        self.lsts["Closest Project Area Division"] = subClas

        self.currLst = 3
        self._ChangeLst()

        
        self.grab_set()#lock root
        self.deiconify()#show
        self.mainloop()

        self.selectbtn.config(state = 'disabled')
        
        self.grab_release()#release root
        self.withdraw()#hile

        return self.GetSelectedPrjArea()


    def _UpdateList(self,lstid):
        self._lstid.config(text=lstid)
        
        self._dsplyEvalsLst = self.lsts[lstid]
        self._evalsstr.set(self._dsplyEvalsLst)

        self._Evals.selection_clear(0, TK.END)
        self.selectbtn.config(state = 'disabled')
    
    def _Select(self):
        try:
            self.quit()
        except:
            pass

    def Close(self):
        res = MB.askyesno('Yes|No', '\
by clicking yes this evaluation will be left out?')
        if res:
            try:
                self.quit()
            except:
                pass
        

    def _ChangeLst(self,loop=False):
        if loop and self.currLst == -1:#recurshon safty
            return
        
        #change index
        self.currLst -= 1
        if self.currLst == -1:
            self.currLst = 2

        if self.lsts[self.lstids[self.currLst]]==[]:
            self._ChangeLst(loop=True)
            return

        self._UpdateList(lstid=self.lstids[self.currLst])
        

    def GetSelectedPrjArea(self):
        try:
            return self._Evals.get(self._Evals.curselection()[0])
        except:
            pass

    def _EvalSlctd(self,e=None):
        self.selectbtn.config(state = 'normal')
        
            
        




#run from this py
if __name__ == "__main__":
    root = TK.Tk()
    w = EvalSelectPopups(root)

    w.Run(reason="",prj='',
              evals=[9,8,7,6,5,4,3,2,1],prjArea=[5,4,3,2,1],subClas=[2,1])
    
    #m = Main()
















