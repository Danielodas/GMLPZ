import os

valid_modes = [
    "Apocalypse",   #B42 & B41
    "Outbreak",     #B42
    "Rising",       #B42
    "Extinction",   #B42
    "Survivor",     #B41
    "Builder",      #B41
    "Sandbox"       #B42 & B41
]

def cliLine():
    print("----------------------------------")


def cliHeader():
    cliLine()
    print("GMLPZ - Windows version - Build 41")
    cliLine()


def getValidNumber(prompt, max_value):
    while True:
        try:
            number = int(input(prompt))
            if 1 <= number <= max_value:
                return number
        except ValueError:
            pass

        print("Invalid selection. Please try again.")


def chooseGamemode():
    print("Gamemodes:")
    for i, mode in enumerate(valid_modes):
        print(f"{i+1}. {mode}")

    return getValidNumber("Choose a gamemode: ", len(valid_modes))


def analyzeModsFile(mods_file):
    try:
        with open(mods_file, "r", encoding="utf-8") as txt:
            lines = txt.readlines()
    except FileNotFoundError:
        print("Error: mods.txt file not found.")
        return

    cliLine()
    print("Mod list:")

    ordinal_num = 1
    for line in lines:
        if "mod =" in line:
            modifyline = line.replace("mod =", f"Mod {ordinal_num} :").rstrip(",\n")
            print(modifyline)
            ordinal_num += 1
    if ordinal_num == 1:
        print("No mods found.")


def analyzeLoad(gamemode):
    gamemode_name = valid_modes[gamemode]
    saves_folder = os.path.join(os.path.expanduser("~"), "Zomboid", "Saves", gamemode_name)

    try:
        loads = os.listdir(saves_folder)
    except FileNotFoundError:
        print("Error: folder not found.")
        return

    if not loads:
        print("No loads found.")
        return

    cliLine()
    print(f"{gamemode_name} loads:")

    for i, load in enumerate(loads):
        print(f"{i+1}. {load}")

    cliLine()

    load_index = getValidNumber("Choose a load: ", len(loads))
    load_name = loads[load_index - 1]

    mods_file = os.path.join(saves_folder, load_name, "mods.txt")
    analyzeModsFile(mods_file)


cliHeader()
gamemode = chooseGamemode() - 1
analyzeLoad(gamemode)

cliLine()
input("Press Enter to exit...")