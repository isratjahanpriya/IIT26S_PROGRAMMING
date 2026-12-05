import codecs
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

PROGRESS = "player_progress.txt"
HEADER = "current_location;next_location;passphrase"
PLACES = {
    0: "home",
    1: "Galba's palace",
    2: "Otho's palace",
    3: "Vitellius' palace",
    4: "Vespasian's palace",
}


def rot13(text):
    """Text-ke ROT13 kore (encode ar decode duto-i ei function)."""
    return codecs.encode(text, "rot_13")


def init_progress():
    """File na thakle prothom bar banay."""
    if not os.path.exists(PROGRESS):
        with open(PROGRESS, "w", encoding="utf-8") as f:
            f.write(HEADER + "\n")
            f.write("0;1;" + rot13("discipline") + "\n")


def read_last_state():
    """Progress file-er shesh data row porhe: (current, next, ciphered passphrase)."""
    with open(PROGRESS, "r", encoding="utf-8") as f:
        rows = [line.strip() for line in f if line.strip()]
    data = [r for r in rows[1:] if r.count(";") == 2 and r.split(";")[0].isdigit()]
    current, nxt, cipher_pass = data[-1].split(";")
    return int(current), int(nxt), cipher_pass


def main():
    init_progress()
    current, nxt, cipher_pass = read_last_state()

    print("Travel starting.")
    print(f"Currently at {PLACES[current]}.")

    
    if nxt not in PLACES:
        print("You have already visited all the palaces.")
        print("Travel ending.")
        return

    passphrase = rot13(cipher_pass)

    print(f"Travelling to {PLACES[nxt]}...")
    print(f"...Arriving to the {PLACES[nxt]}.")
    print("Passing the guard at the entrance.")
    print(f'"{passphrase.capitalize()}!"')

    print("Looking for the message in the palace...")
    gkg_file = f"{nxt}_{passphrase}.gkg"
    try:
        with open(gkg_file, "r", encoding="utf-8") as f:
            ciphered_message = f.read()
    except FileNotFoundError:
        print(f"Could not find the file {gkg_file}. Put it in the same folder as this program.")
        return
    print("Ah, there it is! Seems cryptic.")

    
    lines = ciphered_message.splitlines()
    first_line = lines[0].strip()
    message_part = "\n".join(lines[1:])

    
    with open(PROGRESS, "a", encoding="utf-8") as f:
        f.write(first_line + "\n")
    print("[Game] Progress autosaved!")

    
    print("Deciphering Emperor's message...")
    with open(f"{nxt}-{passphrase}.txt", "w", encoding="utf-8") as f:
        f.write(rot13(message_part) + "\n")
    print("Looks like I've got now the plain version copy of the Emperor's message.")

    print("Time to leave...")
    print("Travel ending.")


main()