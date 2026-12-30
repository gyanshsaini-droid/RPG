# RPG GAME TEXT BASED !!!

import random
import time
import os
import time

def slow_print(text, delay=0.04):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

print()
print("Welcome to text-based -> RPG ⚔️\n")

display_actions = [
    "create a character (c)", "settings (g)", "stats (s)",
    "inventory system (i)", "battle (b)",
    "quests (t)", "quit (q)"
]

actions = [
    "create a character", "c", "settings", "g", "stats", "s",
    "inventory system", "i", "battle", "b",
    "quests", "t", "quit", "q"
]

forest_loot = {
    "Wood": 50,
    "Berries": 20,
    "Mushrooms": 15,
    "Cobblestone": 10,
    "Stone": 10,
    "Animal Food": 4,
    "Iron": 5,
    "Diamond": 1,
    "Ancient Elven Coin": 1
}

cave_loot = {
    "Stone": 35,
    "Cobblestone": 25,
    "Coal": 18,
    "Iron": 12,
    "Copper": 8,
    "Gold": 5,
    "Lapis Lazuli": 4,
    "Redstone": 3,
    "Emerald": 2,
    "Diamond": 1,
    "Ancient Dwarven Coin": 1
}

character_class_database = ("Warrior", "Archer", "Explorer", "King", "W", "A", "E", "K")
display_class = ("Warrior (W)", "Archer (A)", "Explorer (E)", "King (K)")
character_created = False
character_database = {}
character_inventory = []
max_limit_explore = 10
energy = 0
characters_list = []

enemies = {}

# Quest Variables
gold = 0
forest_explored = 0
iron_mined = 0
wood_collected = 0
goblins_killed = 0
wolves_killed = 0

# Shop Variables
shop_limit_a = 0
shop_limit_b = 0
shop_limit_c = 0

while True:
    clear_screen()
    print("==================================================")
    print("                 RPG ADVENTURE GAME               ")
    print("==================================================")
    for action_option in display_actions:
        print(f"{action_option.title()}")
    print("==================================================")

    choice = input("\nWhat Action Would You Like To Do? ").strip().lower()

    if choice == "quit" or choice == "q":
        print("\nThanks for playing! 👋")
        break

    elif choice == "create a character" or choice == "c":
        character_name = input("\nGreat... Name Your Character: ").strip().title()

        print("--------------------")
        for classes in display_class:
            print(classes)
        print("--------------------")

        character_class = input("Choose Your Character Class: ").strip().title()
        while character_class not in character_class_database:
            print("❌ Invalid Class")
            character_class = input("Choose Your Character Class: ").strip().title()

        if character_class in ("Archer", "A"):
            gold += 15
            character_class_name = "Archer"
            enemies = {
                "Harpy Scout": {"HP": 90, "Attack": 18, "Defense": 12, "XP": 35, "Gold": 30},
                "Harpy Rogue": {"HP": 110, "Attack": 22, "Defense": 15, "XP": 50, "Gold": 40},
                "Skyfeather Assassin": {"HP": 140, "Attack": 30, "Defense": 18, "XP": 75, "Gold": 65},
            }
            hp_start = 100
            atk_start, def_start, spd_start = 20, 20, 20

        elif character_class in ("Explorer", "E"):
            gold += 25
            character_class_name = "Explorer"
            enemies = {
                "Cave Stalker": {"HP": 105, "Attack": 20, "Defense": 22, "XP": 45, "Gold": 55},
                "Ancient Guardian": {"HP": 130, "Attack": 24, "Defense": 28, "XP": 65, "Gold": 75},
                "Cursed Relic Golem": {"HP": 165, "Attack": 32, "Defense": 36, "XP": 90, "Gold": 120},
            }
            hp_start = 125
            atk_start, def_start, spd_start = 20, 20, 25

        elif character_class in ("King", "K"):
            gold += 105
            character_class_name = "King"
            enemies = {
                "Rebel Skirmisher": {"HP": 150, "Attack": 35, "Defense": 25, "XP": 80, "Gold": 90},
                "Rebel Warlord": {"HP": 190, "Attack": 45, "Defense": 35, "XP": 120, "Gold": 150},
                "Usurper Tyrant": {"HP": 240, "Attack": 55, "Defense": 45, "XP": 180, "Gold": 300},
            }
            hp_start = 170
            atk_start, def_start, spd_start = 50, 45, 25

        elif character_class in ("Warrior", "W"):
            gold += 35
            character_class_name = "Warrior"
            enemies = {
                "Orc Scraprock": {"HP": 120, "Attack": 28, "Defense": 35, "XP": 60, "Gold": 40},
                "Ironclad Orc": {"HP": 130, "Attack": 35, "Defense": 45, "XP": 85, "Gold": 55},
                "Orc Chieftain": {"HP": 150, "Attack": 48, "Defense": 55, "XP": 140, "Gold": 195}
            }
            hp_start = 120
            atk_start, def_start, spd_start = 40, 35, 25

        character_database = {
            "Character Name": character_name,
            "Enemies Defeated": 0,
            "Gold Earned": gold,
            "Character Class": character_class_name,
            "Level": 1,
            "Max Level": 2,
            "HP": hp_start,
            "Max HP": hp_start,
            "Attack": atk_start,
            "Defense": def_start,
            "Speed": spd_start,
            "XP": 10,
            "Achievements": 1
        }

        player_quest_stats = {
            "Gold (Needed 5000)": gold,
            "Enemies defeated (100)": 0,
            "Attack": character_database["Attack"],
        }

        print("------------------------------------")
        for key, value in character_database.items():
            print(f"{key}: {value}")
        print("------------------------------------")
        characters_list.append(character_database)

        print("CREATED CHARACTER SUCCESSFULLY! 🎉")
        character_created = True

        new_actions = ["explore", "shops","crafting", "energy", "rest", "x", "h", "d", "f", "m", "n", "r", "ender dragon", "ed"]
        for new_act in new_actions:
            if new_act not in actions:
                actions.append(new_act)

        more_actions = ["explore (x)", "shops (h)","crafting (f)", "energy (n)", "rest (r)", "ender dragon (ed)"]
        for m_act in more_actions:
            if m_act not in display_actions:
                display_actions.insert(-1, m_act)

        print("\nYou should go to quests now! 📜")
        input("\nPress Enter to continue...")

    elif choice in actions:
        if not character_created:
            print("\n❌ You must create a character first!")
            input("\nPress Enter to return...")
            continue

        if choice == "stats" or choice == "s":
            print("\n------------------------------------")
            for key, value in player_quest_stats.items():
                print(f"{key}: {value}")
            print("------------------------------------")
            input("\nPress Enter to return...")

        elif choice == "ed" or choice == "ender dragon":
            if character_database["Enemies Defeated"] >= 100 and character_database["Gold Earned"] >= 5000 and character_database["Attack"] >= 1000:
                print("Get Ready...")

                ender_dragon = {
                    "attack": 1000,
                    "defend": 900,
                    "hp": 700,
                }

                display_options = ["Attack (a)", "Defend (d)"]
                options = ["attack", "defend", "a", "d"]

                i = 0
                for option in display_options:
                    i += 1
                    print(f"{i}: {option}")

                b_choice = input("\nWhat action would you like to do? ").lower().strip()

                ran = ["attack", "defend"]

                b_ender_choice = random.choice(ran)

                while ender_dragon["hp"] > 0 and character_database["HP"] > 0:
                    if b_choice in options:
                        if (b_choice == "attack" or b_choice == "a") and (b_ender_choice == "attack"):
                            character_database["HP"] -= ender_dragon["attack"]
                            ender_dragon["hp"] -= character_database["Attack"]
                            print(f"You both ATTACKED!! You're HP: {character_database['HP']} and Ender Dragon's HP: {ender_dragon['hp']}")
                        elif (b_choice == "attack" or b_choice == "a") and (b_ender_choice == "defend"):
                            damage = character_database["Attack"] - ender_dragon["defend"]
                            damage = max(0, damage)
                            ender_dragon["hp"] -= damage
                            print(f"You ATTACKED!! Ender Dragon defends... You're HP: {character_database['HP']} and Ender Dragon's HP: {ender_dragon['hp']}")
                        elif (b_choice == "defend" or b_choice == "d") and (b_ender_choice == "attack"):
                            damage = ender_dragon["attack"] - character_database["Defend"]
                            damage = max(0, damage)
                            character_database["HP"] -= damage
                            print(f"You defended... Ender Dragon ATTACKS!! You're HP: {character_database['HP']} and Ender Dragon's HP: {ender_dragon['hp']}")
                        else:
                            print("You both play defensively... nothing happens this round")
                    else:
                        print("Invalid choice!")

                    b_ender_choice = random.choice(ran)
                    b_choice = input("\nWhat action would you like to do? ").lower().strip()

                if character_database["HP"] <= 0 and ender_dragon["hp"] > 0:
                    print("You lost")
                elif character_database["HP"] > 0 and ender_dragon["hp"] <= 0:
                    print("\nCongratulations. You have defeated the Ender Dragon.")

                    # Rewards and Final Ending...
                    character_database["Gold Earned"] += 1000
                    character_database["Attack"] += 100
                    character_database["Defense"] += 100
                    character_database["HP"] += 1000
                    character_database["Max HP"] += 1000
                    character_database["Master"] = True
                       
                    print()
                    print("\n" + "=" * 60)
                    print("                    THE END")
                    print("=" * 60)

                    time.sleep(2)

                    slow_print("\nYou have defeated the Ender Dragon.")
                    time.sleep(1)

                    slow_print(" The world becomes strangely quiet.")
                    time.sleep(1)

                    slow_print(" You look beyond the battlefield.")
                    time.sleep(1)

                    slow_print(" For a moment, you remember how this journey began.")
                    time.sleep(1)

                    slow_print(" You were only an adventurer...")
                    time.sleep(1)

                    slow_print(" But now, you are THE MASTER.")
                    time.sleep(2)

                    slow_print("\nThe Ender Dragon was not the end.")
                    time.sleep(1)

                    slow_print(" It was only the end of one chapter.")
                    time.sleep(1)

                    slow_print(" Beyond this world...")
                    time.sleep(1)

                    slow_print(" another adventure awaits.")
                    time.sleep(1)

                    print()
                    print("\n💰 Rewards:")
                    print("+1000 Gold")
                    print("+100 Attack")
                    print("+100 Defense")
                    print("+1000 HP")
                    print("🏆 Title Unlocked: THE MASTER")
                    print()

                    slow_print("When the battles fade, what remains?", 0.06)
                    time.sleep(1)

                    slow_print(" Not the gold you gathered.", 0.06)
                    time.sleep(1)

                    slow_print(" Not the weapons you carried.", 0.06)
                    time.sleep(1)

                    slow_print(" Not even the enemies you defeated.", 0.06)
                    time.sleep(1)

                    slow_print(" What remains is the journey.", 0.06)
                    time.sleep(1)

                    slow_print(" The roads you walked.", 0.06)
                    time.sleep(1)

                    slow_print(" The people you met.", 0.06)
                    time.sleep(1)

                    slow_print(" The moments you thought would never end.", 0.06)
                    time.sleep(1)

                    slow_print(" Every ending leaves a door behind.", 0.06)
                    time.sleep(1)

                    slow_print(" And beyond that door...", 0.06)
                    time.sleep(2)

                    slow_print(" there is always another world waiting.", 0.06)
                    time.sleep(2)

                    slow_print(" So rest, traveler.", 0.06)
                    time.sleep(1)

                    slow_print(" Your story is not over.", 0.06)
                    time.sleep(2)

                    print()
                    slow_print("...", 0.06)
                    print()

                    time.sleep(3)
                    slow_print("Thank you for playing...", 0.06)

                    slow_print("\nThe End.", 0.06)
                    break
                else:
                    print("You both lost")

                input("\nPress Enter to return...")
            else:
                print("\n-------------------------------------")
                print("You Haven't Completed The Main Quests")
                print("-------------------------------------")
                print()
                print("Go to quests now!")

                input("\nPress Enter to return...")

        elif choice == "settings" or choice == "g":
            print("\n------------------------------------")
            for key, value in character_database.items():
                print(f"{key}: {value}")
            print("------------------------------------")
            input("\nPress Enter to return...")

        elif choice == "quests" or choice == "t":
            print("\n==========================")
            print("         QUESTS")
            print("==========================")
            print("\n⭐ MAIN QUEST\n" + "-" * 60)
            print("Defeat the Ender Dragon\n\nRequirements:")

            enemies_100_done = f"X Done ({character_database['Enemies Defeated']}/100)" if character_database["Enemies Defeated"] >= 100 else f"  ({character_database['Enemies Defeated']}/100)"
            gold_5000_done = f"X Done ({character_database['Gold Earned']}/5000)" if character_database["Gold Earned"] >= 5000 else f"  ({character_database['Gold Earned']}/5000)"
            attack_earned_1000 = f"X Done ({character_database['Attack']}/5000)" if character_database['Attack'] >= 1000 else f"  ({character_database['Attack']}/1000)"

            print(f"[{enemies_100_done}] Defeat 100 Enemies")
            print(f"[{gold_5000_done}] Earn 5,000 Gold")
            print(f"[{attack_earned_1000}] Attack being 1000")

            print(f"\nReward:\n🔓 Unlock 'Ender Dragon Battle'\n" + "-" * 60)
            print("\n" + "=" * 60 + "\nComplete all Main Quest requirements to unlock\n🐉 Ender Dragon Battle Mode!\n" + "=" * 60)
            input("\nPress Enter to return...")

        elif choice == "explore" or choice == "x":
            print("\n------------------")
            print("      EXPLORE     ")
            print("------------------")

            if character_database["Level"] == 1:
                if energy < max_limit_explore:
                    items = list(forest_loot.keys())
                    weights = list(forest_loot.values())
                    loot_choices = random.choices(items, weights=weights, k=3)

                    character_inventory.extend(loot_choices)
                    energy += 1
                    forest_explored += 1

                    wood_collected += loot_choices.count("Wood")

                    print(f"🌲 You explored the forest and found: {', '.join(loot_choices)}")
                    print(f"⚡ Energy used: {energy}/{max_limit_explore}")
                else:
                    print("❌ Out of energy! Use the 'Rest' action to recover.")

            elif character_database["Level"] == 2:
                if energy < max_limit_explore:
                    items1 = list(forest_loot.keys())
                    weights1 = list(forest_loot.values())
                    forest_loot_choices = random.choices(items1, weights=weights1, k=3)

                    character_inventory.extend(forest_loot_choices)
                    # forest_explored += 1

                    wood_collected += forest_loot_choices.count("Wood")

                    print(f"🌲 You explored the forest and found: {', '.join(forest_loot_choices)}")

                    items2 = list(cave_loot.keys())
                    weights2 = list(cave_loot.values())
                    cave_loot_choices = random.choices(items2, weights=weights2, k=3)

                    character_inventory.extend(cave_loot_choices)
                    energy += 1

                    print(f"🗿You explored the cave and found: {', '.join(cave_loot_choices)}")
                    print(f"⚡ Energy used: {energy}/{max_limit_explore}")
                else:
                    print("❌ Out of energy! Use the 'Rest' action to recover.")

            input("\nPress Enter to return...")

        elif choice == "rest" or choice == "r":
            print("\n💤 Resting...")
            time.sleep(60)
            energy = max(0, energy - 2)
            print(f"✨ Rest complete! Energy lowered to {energy}/{max_limit_explore}")
            input("\nPress Enter to return...")

        elif choice == "battle" or choice == "b":
            print("\n-------------------")
            print("       BATTLE      ")
            print("-------------------")

            enemy_name = random.choice(list(enemies.keys()))
            enemy = enemies[enemy_name].copy()
            print(f"A wild {enemy_name} appeared!")

            while character_database["HP"] > 0 and enemy["HP"] > 0:
                print(f"\nYour HP: {character_database['HP']} | {enemy_name} HP: {enemy['HP']}")
                print("1. Attack (a)\n2. Defend (d)\n3. Run (r)")
                player_choice = input("> ").strip().lower()
                print()

                if player_choice == "run" or player_choice == "r":
                    if random.choice(["Escaped", "Caught"]) == "Escaped":
                        print("💨 You successfully escaped the battle!")
                        break
                    else:
                        print("❌ You failed to escape!")
                        player_choice = "defend"

                enemy_choice = random.choice(["attack", "defend"])

                if (player_choice == "attack" or player_choice == "a") and enemy_choice == "attack":
                    enemy["HP"] -= character_database["Attack"]
                    character_database["HP"] -= enemy["Attack"]
                    print(f"⚔️ Both trade blows! You deal {character_database['Attack']} and take {enemy['Attack']}.")

                elif (player_choice == "attack" or player_choice == "a") and enemy_choice == "defend":
                    damage = max(0, character_database["Attack"] - enemy["Defense"])
                    enemy["HP"] -= damage
                    print(f"🛡️ Enemy defends! You hit through their guard for {damage} damage.")

                elif (player_choice == "defend" or player_choice == "d") and enemy_choice == "attack":
                    damage = max(0, enemy["Attack"] - character_database["Defense"])
                    character_database["HP"] -= damage
                    print(f"🛡️ You defend! You mitigate the blow and take only {damage} damage.")

                elif (player_choice == "defend" or player_choice == "d") and enemy_choice == "defend":
                    print("💤 You both play defensively. Nothing happens this turn.")

                else:
                    print("❌ Invalid action! You lose your turn.")

            if character_database["HP"] <= 0 and enemy["HP"] <= 0:
                print("💥 Double KO! You both fell in battle.")
                character_database["HP"] = character_database["Max HP"]
            elif character_database["HP"] <= 0:
                print("💀 You lost the battle!")
                character_database["HP"] = character_database["Max HP"]
            elif enemy["HP"] <= 0:
                print(f"🎉 You won! Defeated {enemy_name}.")
                character_database["HP"] = character_database["Max HP"]

                character_database["Enemies Defeated"] += 1
                character_database["Gold Earned"] += enemy["Gold"]
                player_quest_stats["Gold (Needed 5000)"] += enemy["Gold"]
                player_quest_stats["Enemies defeated (100)"] += 1
                print(f"💰 Earned {enemy['Gold']} gold!")

            input("\nPress Enter to leave battle...")

        elif choice == "energy" or choice == "n":
            print("\n-----------------------")
            print(f"🔥 Energy used: {energy}/{max_limit_explore}")
            print("-----------------------")
            input("\nPress Enter to return...")

        elif choice in ("shops", "shop", "h"):
            print("\n-------------")
            print("     SHOP    ")
            print("-------------")

            total_list = {
                "Buy a wood sword (increases attack by 5) (costs 20 gold) (A)": 20,
                "Buy a stone sword (increases attack by 10) (costs 30 gold) (B)": 30,
                "Buy a iron sword (increases attack by 15) (costs 40 gold) (C)": 40
            }

            for i, key in enumerate(total_list.keys(), 1):
                print(f"{i}: {key}")

            print()
            buy = input("What would you like to buy (q to quit): ").strip().lower()

            if buy == "a":
                if character_database["Gold Earned"] < 20:
                    print("❌ You do not have enough gold!")
                elif shop_limit_a < 2:
                    character_database["Attack"] += 5
                    player_quest_stats["Attack"] += 5
                    character_database["Gold Earned"] -= 20
                    player_quest_stats["Gold (Needed 5000)"] -= 20
                    for e_name in enemies:
                        enemies[e_name][random.choice(["Attack", "Defense"])] += 2
                    shop_limit_a += 1
                    print("⚔️ Your attack was updated by +5")
                else:
                    print("Limit reached for option a")

            elif buy == "b":
                if character_database["Gold Earned"] < 30:
                    print("❌ You do not have enough gold!")
                elif shop_limit_b < 2:
                    character_database["Attack"] += 10
                    player_quest_stats["Attack"] += 10
                    character_database["Gold Earned"] -= 30
                    player_quest_stats["Gold (Needed 5000)"] -= 30
                    for e_name in enemies:
                        enemies[e_name][random.choice(["Attack", "Defense"])] += 4
                    shop_limit_b += 1
                    print("⚔️ Your attack was updated by +10")
                else:
                    print("Limit reached for option b")

            elif buy == "c":
                if character_database["Gold Earned"] < 40:
                    print("❌ You do not have enough gold!")
                elif shop_limit_c < 2:
                    character_database["Attack"] += 15
                    player_quest_stats["Attack"] += 15
                    character_database["Gold Earned"] -= 40
                    player_quest_stats["Gold (Needed 5000)"] -= 40
                    for e_name in enemies:
                        enemies[e_name][random.choice(["Attack", "Defense"])] += 6
                    shop_limit_c += 1
                    print("⚔️ Your attack was updated by +15")
                else:
                    print("Limit reached for option c")

            input("\nPress Enter to leave shop...")

        elif choice == "inventory system" or choice == "i":
            print("\n------------------")
            print("     INVENTORY    ")
            print("------------------")
            if not character_inventory:
                print("Your inventory is empty.")
            else:
                for idx, items in enumerate(character_inventory, 1):
                    print(f"{idx}: {items}")
            input("\nPress Enter to return...")
        elif choice == "crafting" or choice == "f":
            craftable_items = [
                "wooden sword", "diamond sword", "iron sword", "stone sword", "golden sword" "\n"
                "diamond armor", "iron armor", "stone armor", "leather armor"
            ]

            # Refactor this if you want guys :)

            # def remove_from_inventory(no, item)
            #     for _ in range(no):
            #         character_inventory.remove(item)

            while True:
                print("\n------------------")
                print("     CRAFT    ")
                print("------------------")

                for item in craftable_items:
                    print(item.title())

                print("\n------------------")
                print("     INVENTORY    ")
                print("------------------")
                for item in character_inventory:
                    print(item)

                opt = input("\nWhat would you like to craft/buy (q to exit): ").lower().strip()

                if opt == "q":
                    print("\nLeaving crafting area...")
                    break

                elif opt in craftable_items:
                    # SWORDS

                    if opt == "wooden sword":
                        if character_inventory.count("Wood") >= 4:
                            confirm = input("Craft a Wooden Sword? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(4):
                                    character_inventory.remove("Wood")
                                character_inventory.append("Wooden Sword")
                                print("Successfully crafted a Wooden Sword!")
                                character_database["Attack"] += 4
                        else:
                            print("You don't have enough materials! You need 4x Wood.")
                            input("\nPress Enter to continue...")

                    elif opt == "stone sword":
                        if character_inventory.count("Cobblestone") >= 3 and character_inventory.count("Wood") >= 2 and character_inventory.count("Stone") >= 3:
                            confirm = input("Craft a Stone Sword? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(3):
                                    character_inventory.remove("Cobblestone")
                                for _ in range(3):
                                    character_inventory.remove("Stone")
                                for _ in range(2):
                                    character_inventory.remove("Wood")
                                character_inventory.append("Stone Sword")
                                print("Successfully crafted a Stone Sword!")
                                character_database["Attack"] += 7
                        else:
                            print("You don't have enough materials! You need 2x Wood and 3x Stone.")
                            input("\nPress Enter to continue...")

                    elif opt == "iron sword":
                        if character_inventory.count("Iron") >= 3 and character_inventory.count("Wood") >= 2:
                            confirm = input("Craft an Iron Sword? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(3):
                                    character_inventory.remove("Iron")
                                for _ in range(2):
                                    character_inventory.remove("Wood")

                                character_inventory.append("Iron Sword")
                                print("Successfully crafted an Iron Sword!")
                                character_database["Attack"] += 11
                        else:
                            print("You don't have enough materials! You need 2x Wood and 3x Iron.")
                            input("\nPress Enter to continue...")

                    elif opt == "golden sword":
                        if character_inventory.count("Gold") >= 5 and character_inventory.count("Stone") >= 3:
                            confirm = input("Craft a Gold Sword? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(5):
                                    character_inventory.remove("Gold")
                                for _ in range(3):
                                    character_inventory.remove("Stone")

                                character_inventory.append("Golden Sword")
                                print("Successfully crafted a Golden Sword!")
                                character_database["Attack"] += 13
                        else:
                            print("You don't have enough materials! You need 5x Gold and 3x Stone.")
                            input("\nPress Enter to continue...")

                    elif opt == "diamond sword":
                        if character_inventory.count("Diamond") >= 5 and character_inventory.count("Iron") >= 3:
                            confirm = input("Craft a Diamond Sword? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(5):
                                    character_inventory.remove("Diamond")
                                for _ in range(3):
                                    character_inventory.remove("Iron")

                                character_inventory.append("Diamond Sword")
                                print("Successfully crafted a Diamond Sword!")
                                character_database["Attack"] += 20
                        else:
                            print("You don't have enough materials! You need 5x Diamond and 3x Iron.")
                            input("\nPress Enter to continue...")

                    # ARMOR

                    elif opt == "leather armor":
                        if character_inventory.count("Wood") >= 10 and character_inventory.count("Cobblestone") >= 3 and character_inventory.count("Ancient Elven Coin") >= 2:
                            confirm = input("Craft Leather Armor? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(10):
                                    character_inventory.remove("Wood")
                                for _ in range(2):
                                    character_inventory.remove("Ancient Elven Coin")
                                for _ in range(3):
                                    character_inventory.remove("Cobblestone")

                                character_inventory.append("Leather Armor")
                                print("Successfully crafted a Leather Armor!")
                                character_database["Attack"] += 10
                                character_database["Defend"] += 10
                                character_database["HP"] += 10
                        else:
                            print("You don't have enough materials! You need 10x Wood, 3x Cobblestone, and 2x Ancient Elven Coin.")
                            input("\nPress Enter to continue...")

                    elif opt == "stone armor":
                        if character_inventory.count("Stone") >= 10 and character_inventory.count("Wood") >= 5 and character_inventory.count("Ancient Elven Coin") >= 2 and character_inventory.count("Cobblestone") >= 4 and character_inventory.count("Berries") >= 2:
                            confirm = input("Craft Stone Armor? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(10):
                                    character_inventory.remove("Stone")
                                for _ in range(2):
                                    character_inventory.remove("Ancient Elven Coin")
                                for _ in range(5):
                                    character_inventory.remove("Wood")
                                for _ in range(4):
                                    character_inventory.remove("Cobblestone")
                                for _ in range(2):
                                    character_inventory.remove("Berries")

                                character_inventory.append("Stone Armor")
                                print("Successfully crafted a Stone Armor!")
                                character_database["Attack"] += 16
                                character_database["Defend"] += 16
                                character_database["HP"] += 16
                        else:
                            print("You don't have enough materials! You need 10x Stone, 4x Cobblestone, 5x Wood, 2x Berries, and 2x Ancient Elven Coin.")
                            input("\nPress Enter to continue...")
                    elif opt == "diamond armor":
                        if character_inventory.count("Diamond") >= 4 and character_inventory.count("Cobblestone") >= 10 and character_inventory.count("Ancient Elven Coin") >= 10:
                            confirm = input("Craft Diamond Armor? (y/n): ").lower().strip()
                            if confirm == 'y':
                                for _ in range(4):
                                    character_inventory.remove("Diamond")
                                for _ in range(10):
                                    character_inventory.remove("Ancient Elven Coin")
                                for _ in range(10):
                                    character_inventory.remove("Cobblestone")

                                character_inventory.append("Diamond Armor")
                                print("Successfully crafted a Diamond Armor!")
                                character_database["Attack"] += 27
                                character_database["Defend"] += 27
                                character_database["HP"] += 27
                        else:
                            print("You don't have enough materials! You need 10x Cobblestone, 4x Diamond, 5x Gold and 10x Ancient Elven Coin.")
                            input("\nPress Enter to continue...")
                    # INVALID
                    else:
                        print(f"Crafting for {opt.title()} is coming soon!")
                        input("\nPress Enter to continue...")

                else:
                    print("INVALID CHOICE...")
                    input("\nPress Enter to try again...")
        else:
            print("\n🛠️ IN PROGRESS... This feature is under development by the community!!!!")
            input("\nPress Enter to return...")
    else:
        print("\n❌ Invalid action. Please choose from the menu list below.")
        input("\nPress Enter to retry...")

# NEW FEATURES -> From you guys the community supports this developing
# - MAGIC
# - PROGRESS
# - TRADING
#
# Code You can use to develop features like Side quests and etc ->
#
# CODE FOR THE CRAFTING
#   elif opt == "golden armor":
#     if character_inventory.count("Gold") >= 5 or player_quest_stats["Gold (Needed 5000)"] >= 5 or character_database["Gold Earned"] >= 5 and character_inventory.count("Wood") >= 5 and character_inventory.count("Ancient Elven Coin") >= 5 and character_inventory.count("Stone") >= 5:
#         confirm = input("Craft Golden Armor? (y/n): ").lower().strip()
#         if confirm == 'y':
#             for _ in range(5):
#                 character_inventory.remove("Wood")
#             for _ in range(5):
#                 character_inventory.remove("Ancient Elven Coin")
#             if character_inventory.count("Gold") >= 5:
#                 for _ in range(5):
#                     character_inventory.remove("Gold")
#             for _ in range(5):
#                 character_inventory.remove("Stone")
#             player_quest_stats["Gold (Needed 5000)"] -= 1
#             character_database["Gold Earned"] -= 1
#
#             character_inventory.append("Golden Armor")
#             print("Successfully crafted a Golden Armor!")
#     else:
#         print("You don't have enough materials! You need 5x Gold, 5x Wood, 5x Stone and 5x Ancient Elven Coin.")
#         input("\nPress Enter to continue...")
#
#
# print(f"\n📜 SIDE QUESTS\n" + "-" * 60)
#
#             first_enemy = "X" if character_database["Enemies Defeated"] >= 1 else " "
#             lvl_5_done = "X" if character_database["Level"] >= 5 else " "
#             lvl_10_done = "X" if character_database["Level"] >= 10 else " "
#             lvl_15_done = "X" if character_database["Level"] >= 15 else " "
#             gold_1000_done = "X" if character_database["Gold Earned"] >= 1000 else " "
#
#             print(f"[{first_enemy}] Defeat your first enemy")
#             print(f"[{'X' if forest_explored >= 10 else ' '}] Explore the Forest 10 times ({forest_explored}/10)")
#             print(f"[{'X' if iron_mined >= 25 else ' '}] Mine 25 Iron Ore ({iron_mined}/25)")
#             print(f"[{'X' if wood_collected >= 50 else ' '}] Collect 50 Wood ({wood_collected}/50)")
#             print(f"[ ] Buy your first weapon")
#             print(f"[ ] Craft your first item")
#             print(f"[{lvl_5_done}] Reach Level 5")
#             print(f"[{lvl_10_done}] Reach Level 10")
#             print(f"[{lvl_15_done}] Reach Level 15")
#             print(f"[ ] Find a Treasure Chest")
#             print(f"[{'X' if goblins_killed >= 10 else ' '}] Defeat 10 Goblins ({goblins_killed}/10)")
#             print(f"[{'X' if wolves_killed >= 5 else ' '}] Defeat 5 Wolves ({wolves_killed}/5)")
#             print(f"[{gold_1000_done}] Earn 1,000 Gold")
#             print(f"[ ] Unlock all achievements")
#
#
#   MULTIPLE CHARACTERS -> characters_list = []