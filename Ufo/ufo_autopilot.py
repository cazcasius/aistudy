import time
import math
from ufo_protocol import add_to_protocol

dx = 0
dy = 0

# Distance Function
def distance(p1: tuple,p2: tuple) -> float:
    dx = p1[0] - p2[0]
    dy = p1[1] - p2[1]
    return math.sqrt(dx**2 + dy**2)

# Angle Functions
def angle_q1(p1: tuple, p2: tuple) -> float:

    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    vektor = math.sqrt(dx**2 + dy**2)

    if dx == 0 and dy != 0:
        degree = 90.0
        return degree
    elif dy == 0:
        degree = 0.0
        return degree

    cos = abs(dx) / vektor #abs damit der Winkel im ersten Quadranten richtig berechnet wird.
        #Variablenbestimmung fuer Termberechnung
    pi = 3.141592653589 #Pi bestimmen (da math.pi nicht erlaubt)
    n = 0 #Zaehlervariable
    test = 1.0 #Testwert fuer While-Schleife
    summe = 0.0 #Summe der Terme fuer spaetere Berechnung
    zaehler = 1 #Zaehler
    denominator = 1 #Nenner

    # Schleife, addiert die Terme bis die Testvariable unter 0.000001 faellt. abs fuer das absolut also + und -
    while abs(test) > 0.000001:

        if n > 0: #Ersatz fuer for Schleife
            zaehler = zaehler * (2*n - 1)
            denominator = denominator * (2*n)  
    # ^ Berechnung des Zaehlers 1*...*(2n-1) je nach Zaehlervariable n
    # ^ Berechnung des Nenners 2*...*(2n) je nach Zaehlervariable n
        test = (zaehler / (denominator * (2 * n + 1))) * (cos ** (2 * n + 1))
    # ^ Berechnung des Terms und schreiben in die Test Variable der While Schleife
        summe = summe + test
    # ^ Addieren des Terms auf die Summenvariable
        n = n + 1
    # ^ n erhoehen fuer naechsten Durchlauf

    #----- Grad Berechnung ------

    #Nach While Schleife, PHI ausrechnen:
    phi = (pi / 2) - summe
    #Mit PHI Grad ausrechnen:
    degree = phi * 180 / pi

    #----- Ausgabe ------

    return degree

def angle(p1: tuple, p2: tuple) -> float:
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]

    if dx >= 0 and dy >= 0:
        phi = angle_q1(p1, p2)
    elif dx < 0 and dy >= 0:
        phi = 180 - angle_q1(p1, p2)
    elif dx < 0 and dy < 0:
        phi = 180 + angle_q1(p1, p2)
    else: 
        phi = 360 - angle_q1(p1, p2)

    return phi

# Flight Disctance Functions
def flight_distance(p1: tuple, p2: tuple, z: float) -> float:
    horizontal_distance = distance(p1, p2)
    total_distance = horizontal_distance + z * 2
    return total_distance
    
def flight_distance_mult(destinations: list, z: float) -> float:
    startpoint = (0.0, 0.0)
    total_distance = 0.0
    current_point = startpoint

    for destination in destinations:
        total_distance += flight_distance(current_point, destination, z)
        current_point = destination
    
    if destinations: #Wenn mindestens ein Ziel angeflogen wurde, nur dann wird zum Startpunkt zurückgeflogen.
        total_distance += flight_distance(current_point, startpoint, z)
    return total_distance 

# Format Flight Data Function
def format_flight_data(sim) -> str:
    return (
        f"[x={sim.get_x():.2f} m, y={sim.get_y():.2f} m, z={sim.get_z():.2f} m, "
        f"d={sim.get_d():.2f} deg, i={sim.get_i():.2f} deg, v={sim.get_v():.2f} km/h] "
    )

# Fac function
def fac(m: int =1, n: int =1) -> int:
    if m < n:
        return 1
    s = n * fac(m, n + 1)
    return s

# Flight Functions
def fly_to(sim, p : tuple, z: float) -> None:
    takeoff(sim, z)
    cruise(sim, p)
    landing(sim)

def takeoff(sim, z: float) -> None:
    # The ufo flies vertically upwards at 10 km/h.
    print(format_flight_data(sim) + "takeoff with 10 km/h to alt " + str(z) + " m...")
    sim.set_i(90)
    sim.request_delta_v(10)

    # Before reaching the target altitude, the ufo brakes to 1 km/h.
    while sim.get_z() < z - 2:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...slow down to 1 km/h... ")
    sim.request_delta_v(-9)
    
    # When the ufo is close, it stops and aligns itself horizontally.
    while sim.get_z() < z - 0.05:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...stop and turn horizontal")
    sim.request_delta_v(-1)
    sim.set_i(0)

def cruise(sim, p: tuple) -> None:
    # The ufo started in the current position.
    fro_x = sim.get_x()
    fro_y = sim.get_y()
    # Frox und Froy müssen in ein tupel gespeichert werden.
    p2 = (fro_x, fro_y)
    add_to_protocol(p2)

    # Continue toward the destination. The distance to be flown is dist.
    sim.set_d(int(angle(p2, p)))
    dist = sim.get_dist() + distance(p2, p)
    
    # The ufo accelerates to 15 km/h.
    print(format_flight_data(sim) + "go " + str(sim.get_d()) + " deg with 15 km/h...")
    sim.request_delta_v(15)
    
    # When the distance to the destination is 4 m, the ufo brakes to 1 km/h.
    while dist - sim.get_dist() > 4:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...slow down to 1 km/h... ")
    sim.request_delta_v(-14)

    # When the distance to the destination is 0.05 m, the ufo stops.
    while dist - sim.get_dist() > 0.05:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...stop")
    sim.request_delta_v(-1)

def landing(sim) -> None:
    # The ufo flies vertically downwards at 10 km/h.
    print(format_flight_data(sim) + "landing with 10 km/h")
    sim.set_i(-90)
    sim.request_delta_v(10)
    
    # When the altitude reaches 3 m, the ufo brakes to 1 km/h.
    while sim.get_z() > 3:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...slow down to 1 km/h...")
    sim.request_delta_v(-9)
    
    # The ufo has landed when the altitude is less than or equal to 0.
    while sim.get_z() > 0:
        time.sleep(0.05)
    print(format_flight_data(sim) + "...happily landed")
