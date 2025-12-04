from Diak import Diak

def sorokba() -> list[str]:
    f = open("suli.txt", "r", encoding="UTF-8")
    f.readline()
    sorok = f.readlines()
    f.close()
    return sorok


def objektum_listaba(sorok: list[str]) -> list[Diak]:
    diakok = []
    for i in range(len(sorok)):
        adatok = sorok[i].strip().split("/")
        diak = Diak(adatok[0], adatok[1], adatok[2])
        diakok.append(diak)
    return diakok

def lista_kiiras(diakok: list[Diak]):
    for i in range(len(diakok)):
        print(diakok[i])

def atlag(diakok: list[Diak]):
    osszes = 0
    hossz = len(diakok)
    for i in range(hossz):
        osszes += diakok[i].atlag
    return osszes / hossz

def teljes():
    sorok = sorokba()
    diakok = objektum_listaba(sorok)
    print(diakok[0].nev) #teszt
    lista_kiiras(diakok)
    print(len(diakok))
    print(f"A suliátlag: {atlag(diakok):.5f}")
    print(f"A suliátlag: {round(atlag(diakok),5)}")
    