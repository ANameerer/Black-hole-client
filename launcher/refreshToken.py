import json
import os
from mcauth3 import MCMSA
import minecraft_launcher_lib

minecraft_directory = minecraft_launcher_lib.utils.get_minecraft_directory()
client_directory = os.path.join(minecraft_directory, "black_hole_Client")
daten_path = os.path.join(client_directory, "daten.json")

auth = MCMSA()

if os.path.exists(daten_path):
  with open(daten_path, "r", encoding="utf-8") as file:
    daten = json.load(file)

  try:
    neue_daten = auth.refresh_auth(daten["RT"])
    daten["name"] = neue_daten["profile"]["name"]
    daten["ID"] = neue_daten["profile"][
        "id"
    ]  # Hinweis: Auf Großschreibung 'ID' wie in auth.py geachtet
    daten["ac"] = neue_daten["tokens"]["minecraft_access_token"]
    daten["RT"] = neue_daten["tokens"]["microsoft_refresh_token"]

    with open(daten_path, "w", encoding="utf-8") as file:
      json.dump(daten, file, indent=4, ensure_ascii=False)

    print("token ist refeshed")

  except Exception as e:
    print(f"Fehler: {e}")
    print("neu")
