import json
import os
import webbrowser
from mcauth3 import MCMSA
import minecraft_launcher_lib

minecraft_directory = minecraft_launcher_lib.utils.get_minecraft_directory()
client_directory = os.path.join(minecraft_directory, "black_hole_Client")

auth = MCMSA()
device_info = auth.start_auth()
webbrowser.open(device_info["verification_uri"])
print(f"Code: {device_info['user_code']}")

result = auth.finish_auth(device_info)
name = result["profile"]["name"]
RT = result["tokens"]["microsoft_refresh_token"]
ac = result["tokens"]["minecraft_access_token"]
ID = result["profile"]["id"]

os.makedirs(client_directory, exist_ok=True)

acount = {
	"name": name,
	"RT": RT,
	"ac": ac,
	"ID": ID}

with open(
    os.path.join(client_directory, "daten.json"), "w", encoding="utf-8"
) as file:
  json.dump(acount, file, indent=4, ensure_ascii=False)
