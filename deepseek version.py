import os
import threading
import FreeSimpleGUI as sg
import pandas as pd


def check_chars(folder, window):
    """Scans files/folders for invalid characters in a background thread"""
    val_list = []
    for (current_folder, folders, files) in os.walk(folder):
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
                    '|' in str_file_name):
                val_list.append(f"{current_folder}/{str_file_name}")

        for folder_name in folders:
            str_folder_name = str(folder_name)
            if str_folder_name.endswith(" ") or str_folder_name.startswith(" "):
                val_list.append(f"{current_folder}/{str_folder_name}")

    # Send results back to main thread
    window.write_event_value('-SCAN_COMPLETE-', val_list)


# --- GUI Setup ---
layout = [
    [sg.Text("Choose folder:"), sg.Input(), sg.FolderBrowse("Choose", key="folder")],
    [sg.Button("Submit", key="Submit")]
]

window = sg.Window("OneDrive Character Checker", layout)

while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED:
        break
    if event == "Submit":
        # Start scan in background thread
        threading.Thread(
            target=check_chars,
            args=(values["folder"], window),
            daemon=True
        ).start()
    elif event == '-SCAN_COMPLETE-':
        # Handle results in main thread
        results = values
        try:
            if not results:
                sg.popup("No invalid characters found!\nReady for OneDrive upload.",
                         title="Success")
            else:
                pd.DataFrame(results).to_excel("invalid_names.xlsx",
                                               header=False,
                                               index=False)
                sg.popup(f"Found {len(results)} issues.\nSaved to invalid_names.xlsx",
                         title="Scan Complete")
        except Exception as e:
            sg.popup_error(f"Error saving results:\n{e}", title="Error")

window.close()