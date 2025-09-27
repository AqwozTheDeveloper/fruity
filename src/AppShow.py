# search.py
import os


paths = [
    os.path.expandvars(r'%APPDATA%\Microsoft\Windows\Start Menu\Programs'),
    os.path.expandvars(r'%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs')
]

#find .lnk files
apps = []
for path in paths:
    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith(".lnk"):
                apps.append(file.replace(".lnk", ""))

def searchApp(query=""):

    if query == "":
        return apps.copy() 
    results = []
    for app in apps:
        if query.lower() in app.lower():
            results.append(app)
    return results



