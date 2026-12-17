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
        # get rod
        rod_key = player_data.get("rod", "stick")
        rod = Lib.rods[rod_key]

        # get rarity
        rolled_tier = random.choices(
            list(rod["tier_weights"].keys()),
            weights=list(rod["tier_weights"].values()),
            k=1
        )[0]

        # get fish
        tier_pool = Lib.loot_tiers[rolled_tier]
        caught_fish = random.choice(list(tier_pool.keys()))

        # points
        received = tier_pool[caught_fish]["points"]
        player_data["points"] += received

        # save
        with open("save.json", "w") as file:
            json.dump(save_data, file, indent=4)

        # print
        label = Lib.tier_labels[rolled_tier]
        print(f"You caught: {label} {caught_fish} (+{received} pts) | Total: {player_data['points']} pts")

    elif command == "help":
        print("commands: fish, shop, settings, help, exit")

    elif command == "account_create":
        new_name = ""
        while not new_name:
            new_name = input("what would you like to name your next account? \n> ").strip()
            
            if new_name in save_data["profiles"]:
                print(f"This account already exists!")
                new_name = ""

        save_data["profiles"][new_name] = {
            "points": 0,
            "rod": "stick",
        }
        save_data["active_player"] = new_name
        current_user = new_name
        player_data = save_data["profiles"][current_user]

        with open("save.json", "w") as file:
            json.dump(save_data, file, indent=4)
        print(f"Account '{new_name}' created successfully")

    elif command == "account_switch":
        while True:
            available = ", ".join(save_data["profiles"].keys())
            print(f"Available accounts: {available} \nalso you can type exit")
            switch_name = input("Type a name of account you want to switch \n> ").strip()
            if switch_name == "exit":
                print("Switch cancelled.")
                break
            if switch_name in save_data["profiles"]:
                save_data["active_player"] = switch_name
                current_user = switch_name
                player_data = save_data["profiles"][current_user]
                with open("save.json", "w") as file:
                    json.dump(save_data, file, indent=4)
                print("Switched successfully")
                break
            else:
                print("This account don't exist")
    elif command == "shop":
        print("\n=== FISHING ROD SHOP ===")
        print(f"Your balance: {player_data['points']} pts")
        print(f"Currently equipped: {Lib.rods[player_data['rod']]['name']}\n")
        print("Available rods:")

        # 1. Wypisujemy wszystkie wędki z bazy
        for rod_id, rod_info in Lib.rods.items():
            # Oznaczamy wędkę, którą gracz już ma
            status = "[EQUIPPED]" if rod_id == player_data["rod"] else f"{rod_info['price']} pts"
            print(f"  - {rod_id.ljust(12)}: {rod_info['name'].ljust(26)} | Price: {status}")

        print("\nType rod ID to buy, or 'cancel' to exit shop.")
        choice = input("shop > ").strip().lower()

        if choice == "cancel" or not choice:
            print("Left the shop.")

        elif choice not in Lib.rods:
            print(f"There is no rod with ID '{choice}'!")

        elif choice == player_data["rod"]:
            print("You already have this rod equipped!")

        else:
            selected_rod = Lib.rods[choice]
            cost = selected_rod["price"]

            # Sprawdzamy, czy gracza stać na zakup
            if player_data["points"] < cost:
                missing = cost - player_data["points"]
                print(f"You don't have enough points! Missing: {missing} pts.")
            else:
                # Transakcja
                player_data["points"] -= cost
                player_data["rod"] = choice

                # Zapisujemy zakup do pliku
                with open("save.json", "w") as file:
                    json.dump(save_data, file, indent=4)

                print(f"\nCongratulations! You bought and equipped: {selected_rod['name']}!")
                print(f"Remaining balance: {player_data['points']} pts.\n")
    elif command == "exit":
        break

    else:
        print("invalid command")