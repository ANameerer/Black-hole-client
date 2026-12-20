import os
import json
from mcauth3 import MCMSA

auth = MCMSA()
with open(os.path.expanduser('~/.minecraft/black_hole_Client/daten.json'), "r", encoding="utf-8") as file:
	daten = json.load(file)

main_folder = os.path.exists(os.path.expanduser('~/.minecraft/black_hole_Client'))

if main_folder == True:


	try:
		neue_daten = auth.refresh_auth(daten["RT"])
		daten["name"] = neue_daten["profile"]["name"]
		daten["id"] = neue_daten["profile"]["id"]
		daten["ac"] = neue_daten["tokens"]["minecraft_access_token"]
		daten["RT"] = neue_daten["tokens"]["microsoft_refresh_token"]

		with open(os.path.expanduser('~/.minecraft/black_hole_Client/daten.json'), "w", encoding="utf-8") as file:
			json.dump(daten, file, indent=4, ensure_ascii=False)
		
		# HIERHIN gehört die Ausgabe für den erfolgreichen Refresh!
		print("token ist refeshed")

	except Exception as e:
		# Das wird nur ausgeführt, wenn der Refresh fehlschlägt!
		print(f"Fehler: {e}")
		print("neu")
