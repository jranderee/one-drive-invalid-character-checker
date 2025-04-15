import os
import FreeSimpleGUI as sg
import pandas as pd
import openpyxl
from functions import check_chars

label1 = sg.Text("Choose folder:")
input1 = sg.Input()
choose_button = sg.FolderBrowse("Choose", key="folder")
submit_button = sg.Button("Submit", key="Submit")


layout = [
    [label1,input1,choose_button],
    [submit_button]
]

window = sg.Window("OneDrive character", layout)

while True:
    event, values = window.read()
    print(event, values)
    if event == sg.WIN_CLOSED:
        break
    if event == "Submit":
        results = []
        check_chars(val_list=results, folder=values["folder"])
        try:
            if not results:
                sg.popup("""
                Congratulations! No invalid characters characters were found! You are ready to upload your data to OneDrive
                """, title="Success")
            else:
                pd.DataFrame(results).to_excel("output2.xlsx", header=False, index=False)
                sg.popup("Excel file of offending files & folders successfully generated!",
                         title="Invalid characters found!")
        except Exception as e:
            sg.popup_error(f"❌ Failed to generate Excel file!\nError: {e}", title="Error")



