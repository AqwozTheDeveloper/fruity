import os
import json

# plugins klasörünün yolu
plugins_path = os.path.abspath("../plugins")

# Zorunlu alanlar
required_fields = [
    "PluginName",
    "PluginVersion",
    "PluginDescription",
    "PluginAuthor",
    "PluginGithubPage"
]

if os.path.exists(plugins_path) and os.path.isdir(plugins_path):
    for plugin_folder in os.listdir(plugins_path):
        folder_path = os.path.join(plugins_path, plugin_folder)
        if os.path.isdir(folder_path):
            plugin_file = os.path.join(folder_path, "fruity.plugin.json")
            if os.path.exists(plugin_file):
                with open(plugin_file, "r", encoding="utf-8") as f:
                    try:
                        data = json.load(f)
                        # Zorunlu alanlar var mı kontrol et
                        if all(field in data for field in required_fields):
                            print(f"Handling plugin: {plugin_folder}")
                            print(data)
                            print("-" * 30)
                        else:
                            print(f"{plugin_folder} eksik zorunlu alanlara sahip, handle edilmiyor.")
                    except json.JSONDecodeError:
                        print(f"{plugin_file} içinde geçersiz JSON var!")
            else:
                print(f"{plugin_folder} içinde fruity.plugin.json bulunamadı.")
else:
    print(f"{plugins_path} bulunamadı.")


def HandlePlugin(plugin_folder):
    folder_path = os.path.join(plugins_path, plugin_folder)
    plugin_file = os.path.join(folder_path, "fruity.plugin.json")
    with open(plugin_file, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data