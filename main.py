import os
import threading
import FreeSimpleGUI as sg
import pandas as pd
import openpyxl


def check_chars(folder, window):
    """Scans files/folders for invalid characters, and returns a list of offending files & folders."""
    val_list = []
    for (current_folder, folders, files) in os.walk(folder):
        for file_name in files:
            if file_name.startswith("."):
                continue
            else:
                try:
                    str_file_name = str(file_name)
                    window.write_event_value("-CURRENT_FILE-", str_file_name)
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
                        val_list.append(str(current_folder) + "/" + str_file_name)
                except Exception as e:
                    print(f"Skipped {file_name} (error: {e})")
                    continue

        for folder_name in folders:
            try:
                str_folder_name = str(folder_name)
                if (str_folder_name.endswith(" ") or
                    str_folder_name.startswith(" ") or
                    any(c in str_folder_name for c in ['"', '*', ':', '<', '>', '?', '/', '\\', '|'])
                    ):
                    val_list.append(str(current_folder) + "/" + str_folder_name)
            except Exception as e:
                print(f"Skipped folder {folder_name} (error: {e})")
                continue

    #send results back to main thread
    window.write_event_value("-SCAN_COMPLETE-", val_list)


#--- GUI set up ---
label1 = sg.Text("Choose folder:")
input1 = sg.Input()
choose_button = sg.FolderBrowse("Choose", key="folder")
submit_button = sg.Button("Submit", key="Submit")
progress_text = sg.Text("", key="progress")

layout = [
    [label1,input1,choose_button],
    [submit_button, progress_text]
]

window = sg.Window("OneDrive character", layout)

while True:
    event, values = window.read()
    print(event, values)
    if event == sg.WIN_CLOSED:
        break
    if event == "Submit":
        if not values["folder"]:
            sg.popup("Please select a folder.", title="no folder selected")
        else:
            threading.Thread(target=check_chars,
                             args=(values["folder"], window),
                             daemon=True).start()
    elif event == "-CURRENT_FILE-":
        # Update progress with current file being scanned
        window["progress"].update(f"Scanning in progress...\nCurrent file: {values['-CURRENT_FILE-']}")
    elif event == "-SCAN_COMPLETE-":
        progress_text.update("")
        results = values["-SCAN_COMPLETE-"]
        try:
            if not results:
                sg.popup("""
                       Congratulations! No invalid characters characters were found! You are ready to upload your data to OneDrive
                       """, title="Success")
            else:
                pd.DataFrame(results).to_excel("invalid_names.xlsx",
                                               header=False,
                                               index=False)
                sg.popup(f"Found {len(results)} issues.\nSaved to invalid_names.xlsx",
                         title="Scan Complete")
        except Exception as e:
            sg.popup_error(f"❌ Failed to generate Excel file!\nError: {e}", title="Error")

window.close()

