import webbrowser
import os
import json
from mcauth3 import MCMSA
auth = MCMSA()
device_info = auth.start_auth()
webbrowser.open(device_info['verification_uri'])
print(f"Code: {device_info['user_code']}")
result = auth.finish_auth(device_info)
name = result['profile']['name']
RT = result['tokens']['microsoft_refresh_token']
ac = result['tokens']['minecraft_access_token']
ID = result["profile"]["id"]

main_folder = os.path.exists(os.path.expanduser('~/.minecraft/black_hole_Client'))

if main_folder == False:
	os.makedirs(os.path.expanduser("~/.minecraft/black_hole_Client"), exist_ok=True)
	fileT = os.path.expanduser("~/.minecraft/black_hole_Client/Talk.txt")
	with open(fileT, "w") as f:
		print("done") 


acount = {
	"name": name,
	"RT": RT,
	"ac": ac,
	"ID": ID
}
with open(os.path.expanduser("~/.minecraft/black_hole_Client/daten.json"), "w", encoding="utf-8") as file:
    json.dump(acount, file, indent=4, ensure_ascii=False)
