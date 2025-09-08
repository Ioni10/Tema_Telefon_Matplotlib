import re

def numar_telefon(mesaje):
    telefoane = []
    patern = r'(?:\+40\s?|0)\d(?:[\s.-]?\d){8,9}'
    for mesaj in mesaje:
        nr_gasit = re.findall(patern, mesaj)
        for tel in nr_gasit:
            lipit = re.sub(r"\D", "", tel)
            if lipit.startswith("0"):
                lipit = "+40" + lipit[1:]
            elif lipit.startswith("40"):
                lipit = "+40" + lipit[2:]

            if lipit not in telefoane:
                telefoane.append(lipit)
    return telefoane

mesaje = ["Va rog sa ma sunati la 0722-123-456", "contact: +40 744 321 999" , "numar: 0744123456"]
print(numar_telefon(mesaje))
