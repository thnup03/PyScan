import os

def get_file(directory,extensions=('.txt','.log','.csv')):
    files=[]

    if not os.path.exists(directory):
        print(f"Directory '{directory}' does not exist.")
        return []
    
    for file in os.listdir(directory):
        full_path=os.path.join(directory,file)

        if os.path.isfile(full_path) and file.endswith(extensions):
            files.append(full_path)

    return files
