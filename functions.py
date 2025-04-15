import os
import openpyxl


def check_chars(val_list, folder):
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
                    '|' in str_file_name
            ):
                val_list.append(str(current_folder) + "/" + str_file_name)

        for folder_name in folders:
            str_folder_name = str(folder_name)
            if str_folder_name.endswith(" ") or str_folder_name.startswith(" "):
                val_list.append(str(current_folder) + "/" + str_folder_name)