def sorokba() -> list[str]:
    f = open("suli.txt", "r", encoding="UTF-8")
    f.readline()
    sorok = f.readlines()
    f.close()
    return sorok


def objektum_listaba(sorok: list[str]):
    diakok = []
    for i in range(len(sorok)):
        adatok = sorok[i].strip().split("/")

def teljes():
    sorok = sorokba()