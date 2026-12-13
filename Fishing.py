import random
import Lib
import os
import json



if os.path.exists("save.json"):
    try:
        with open("save.json", "r") as file:
            save_data = json.load(file)
    except json.JSONDecodeError:
        # if file is empty or corrupted
        save_data = {"active_player": None, "profiles": {}}
else:
    save_data = {"active_player": None, "profiles": {}}

if save_data["active_player"] is None or len(save_data["profiles"]) == 0:
    print("It's time to create your first account")
    name = ""
    while not name:

        name = input("What name would you like to choose:\n> ").strip()

    save_data["profiles"][name] = {
        "points": 0,
        "rod": "stick",
    }

    save_data["active_player"] = name
    with open("save.json", "w") as file:
       json.dump(save_data, file, indent=4)

    print(f"account {name} created successfully")

current_user = save_data["active_player"]
player_data = save_data["profiles"][current_user]

print(f"Logged in as: {current_user}")
print(f"Points: {player_data['points']} | Rod: {player_data['rod']}\n")

while True:
    command = input("- ")

    if command == "fish":
        x = random.choices(
            list(Lib.loot.keys()),
            weights=[r["weight"] for r in Lib.loot.values()],
            k=1
        )
        recived = Lib.loot[x[0]]["points"]
        player_data["points"] += recived
        # save to file
        with open("save.json", "w") as file:
            json.dump(save_data, file)
        print(f"you catched: {x[0]}    you have: {player_data["points"]} points")

    elif command == "help":
        print("commands: fish, shop, settings, help, exit")

    elif command == "account_create":
        new_name = input("what would you like to name your next account? \n> ").strip()

    elif command == "account_switch":
        print("a")

    elif command == "exit":
        break

    else:
        print("invalid command")