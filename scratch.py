import os
import pandas as pd


folder_path = "/Users/joelranderee/Documents"
list_of_folders_and_files = []

for (current_folder, folders_in_current_folder, files_in_current_folder) in os.walk(folder_path):
    list_of_folders_and_files.append(str(current_folder))
    list_of_folders_and_files.append(str(folders_in_current_folder))
    list_of_folders_and_files.append(str(files_in_current_folder))

pd.DataFrame(list_of_folders_and_files).to_excel("output.xlsx", header=False, index=False)





