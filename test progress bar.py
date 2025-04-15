import os
import FreeSimpleGUI as sg
import pandas as pd
import openpyxl
import threading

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
        for (current_folder, folders, files) in os.walk(values["folder"]):
            for file_name in files:
                str_file_name = str(file_name)
                if (str_file_name.endswith(" ") or
                    str_file_name.startswith(" ") or
                    '"' in str_file_name or
                    '*' in str_file_name or
                    ':' in str_file_name or
                    '<' in str_file_name or
                    '>' in str_file_name or
                    '?' in str_file_name or
                    '/' in str_file_name or
                    '\\' in str_file_name or
                    '|' in str_file_name
                    ):
                    results.append(str(current_folder) + "/" + str_file_name)

            for folder_name in folders:
                str_folder_name = str(folder_name)
                if str_folder_name.endswith(" ") or str_folder_name.startswith(" "):
                    results.append(str(current_folder) + "/" + str_folder_name)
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



