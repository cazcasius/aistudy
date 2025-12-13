import math
import matplotlib.pyplot as plt

protocol: list = []
#tests for rounding
#points = [(10.1, -5.99), (5.0, 1.2), (6.1, 0.0)]


def add_to_protocol(p: tuple) -> None: 
    protocol.append(p)
    return

def round_to_step(x, step, round_up=True):
        if step <= 0:
             return x
        
        if round_up:
            return math.ceil(x / step) * step
        else:
            return math.floor(x / step) * step
    #teilt durch step, ceil rundet auf und floor rundet ab und *step bringt uns auf die nächste step - stelle.

def bbox(points:list, step:int)-> tuple:
    
    if not points or step <= 0:
         return (0, 0, 0, 0)

    minix = 0 
    maxix = 0
    miniy = 0
    maxiy = 0
    
    first_points = [t[0] for t in points]
    second_points = [t[1] for t in points]
    # Zieht aus den Tupeln die einzelnen x und y Werte

    maxix = max(first_points)
    minix = min(first_points)
    maxiy = max(second_points)
    miniy = min(second_points)

    maxixrd = round_to_step(maxix, step, round_up=True)
    minixrd = round_to_step(minix, step, round_up=False)
    maxiyrd = round_to_step(maxiy, step, round_up=True)
    miniyrd = round_to_step(miniy, step, round_up=False)

    #maxixrd = round(maxix, 5)
    #minixrd = round(minix, 5)
    #maxiyrd = round(maxiy, 5)
    #miniyrd = round(miniy, 5)
    # Funktioniert nicht wie erwartet
    
    return (minixrd, maxixrd, miniyrd, maxiyrd)


def plot_protocol() -> None:
    x = []
    y = []

    for i in protocol + [(0.0, 0.0)]:
         x.append(i[0])
         y.append(i[1])

    # Bounding Box bestimmen
    minx, maxx, miny, maxy = bbox(protocol + [(0.0, 0.0)], 10)

    # Punkte zeichnen
    plt.plot(x, y)

    # Gitternetz
    for i in range(minx, maxx + 1, 10):
        plt.plot([i, i], [miny, maxy], ":", color="lightgray")

    for j in range(miny, maxy + 1, 10):
        plt.plot([minx, maxx], [j, j], ":", color="lightgray")

    # Kreis
    plt.plot(0, 0, "o", color="black")

    # Achsenbeschriftungen und Titel
    plt.xlabel("X-Achse")
    plt.ylabel("Y-Achse")

    plt.legend()
    plt.show()

#Quellen: https://www.datacamp.com/de/tutorial/python-round-to-two-decimal-places?dc_referrer=https%3A%2F%2Fwww.google.com%2F
# Rundungsfunktion.
#https://www.w3schools.com/python/ref_math_floor.asp
#math.floor Funktion




     