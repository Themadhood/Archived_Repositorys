__Program__     = "ReadExcel"    
__Programer__   = "Themadhood Pequot"
__Date__        = "9/10/2024"
__Version__     = "0.0.1"
__Update__      = ""
__Info__        = ""

# Python program to read an excel file

VersionLst = [f"{__Program__}: {__Version__}"]
  
# import openpyxl module 
import openpyxl


  

def _GetAllValues(sheet):
    """this function removes frozen cols with None as data"""
    Recoreds = []
    rows = []
    for row in sheet.iter_rows(values_only=True):
        rows.append(list(row))
    
    id_Row = rows.pop(0)
    while rows > []:
        dct_Row = {}
        row = rows.pop(0)
        #remove blank rows
        if row[0] == None:
            break
        #remove blank
        for col in range(0,len(id_Row)):
            dct_Row.update({id_Row[col]:row[col]})
        Recoreds.append(dct_Row)
    return Recoreds


def ReadExcel(path):
    # open the workbook
    wb_obj = openpyxl.load_workbook(path)

    # Get active sheet object
    sheet_obj = wb_obj.active

    #get records
    records = _GetAllValues(sheet_obj)
    
    return records

def FindKeys(lstKeys):
    keys = {"Encampment":'General Exhibits) Which genral encampment',
            "Name":'Full Name (Last, First)',
            "Project Area":"Division Name",
            "Sub Class":'Class Name',
            "County":'County',
            "ID":"Entry Number"}
    return keys
    """
    for key in lstKeys:
        #Find ID Key
        if key in ["Id","id","ID",
                   "Entry Number","entry number","ENTRY NUMBER",
                   "Entry Id","entry id","ENTRY ID"]:
            keys["ID"] = key

        #find Project Area
        elif key in ["Project Area","project area","PROJECT AREA",
                     "Division Name","dnivision name","DIVISION NAME",
                     "Division","dnivision","DIVISION"]:
            keys["Project Area"] = key

        #find Name
        elif key in ["Project Area","project area","PROJECT AREA",
                     "Division Name","dnivision name","DIVISION NAME",
                     "Division","dnivision","DIVISION"]:
            keys["Project Area"] = key
        


""""""
Encampment:	None
Name:	None
Sub Class:	None
County:	None

[
'County'
'Full Name (Last, First)'
'Class Name'
'General Exhibits) Which genral encampment'
]
"""























