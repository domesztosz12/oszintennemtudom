# main.py

print("Üdv a játékomban!")

playerName = input("Kérlek adj meg egy játékosnevet: ")

menuBlock = "#####################"

day = 1

while True:
    print(menuBlock)
    print(f"~~ Day {day} ~~".center(len(menuBlock)))
    print(menuBlock)

    choice = int(input("Válassz egy opciót 1-4: "))

    while choice not in range(1, 5):
        choice = int(input("Nem jó választás, adj meg egy jó választást 1-4ig:"))
    day += 1