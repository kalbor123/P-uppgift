def läs_menyval(giltiga_val):
    while True:
        val = input("Välj: ").strip()
        if val in giltiga_val:
            return val
        print("Felaktigt val, försök igen.")

def läs_heltal(prompt):
    while True:
        val = input(prompt).strip()
        if val.isdigit():        # fungerar för 0, 1, 2, 3 ...
            return int(val)
        print("Du måste skriva ett heltal.")
