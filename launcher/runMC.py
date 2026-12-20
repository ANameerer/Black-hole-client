import json
import os
import minecraft_launcher_lib
import subprocess
try:
	MCversion = "1.21.11"
	datei_pfad = os.path.expanduser("~/.minecraft/black_hole_Client/daten.json")
	with open(datei_pfad, "r", encoding="utf-8") as file:
		daten = json.load(file)
	name = daten["name"]
	ac = daten["ac"]
	ID = daten["ID"]
	game_directory = os.path.expanduser(f"~/.minecraft/black_hole_Client/{MCversion}/")
	if game_directory == False:
		os.makedirs(game_directory, exist_ok=True)



	minecraft_directory = minecraft_launcher_lib.utils.get_minecraft_directory()
	latest_release = minecraft_launcher_lib.utils.get_latest_version()["release"]

	minecraft_launcher_lib.install.install_minecraft_version("1.21.11", minecraft_directory)
	options = {
		"username": name,
		"uuid": ID,
		"token": ac,
		"gameDirectory": os.path.expanduser(f"~/.minecraft/black_hole_Client/{MCversion}/")
	}
	minecraft_command = minecraft_launcher_lib.command.get_minecraft_command("1.21.11", minecraft_directory, options)
	subprocess.run(minecraft_command)
except:
	print("sign in befor play")
