import json
import os
import subprocess
import minecraft_launcher_lib

try:
  MCversion = "1.21.11"
  minecraft_directory = minecraft_launcher_lib.utils.get_minecraft_directory()
  client_directory = os.path.join(minecraft_directory, "black_hole_Client")
  datei_pfad = os.path.join(client_directory, "daten.json")

  with open(datei_pfad, "r", encoding="utf-8") as file:
    daten = json.load(file)

  name = daten["name"]
  ac = daten["ac"]
  ID = daten["ID"]

  game_directory = os.path.join(client_directory, MCversion)
  os.makedirs(game_directory, exist_ok=True)

  minecraft_launcher_lib.install.install_minecraft_version(
      MCversion, minecraft_directory
  )

  options = {
      "username": name,
      "uuid": ID,
      "token": ac,
      "gameDirectory": game_directory,
  }

  minecraft_command = minecraft_launcher_lib.command.get_minecraft_command(
      MCversion, minecraft_directory, options
  )
  subprocess.run(minecraft_command)

except FileNotFoundError:
  print("sign in befor play")
except Exception as e:
  print(f"Fehler beim Starten: {e}")
