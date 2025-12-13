import itertools
#from operator import itemgetter
from ufo_autopilot import flight_distance_mult

# Fac Function

def fac(m: int = 1, n: int = 1) -> int:
    # Fall das M und N negativ sind
    if m < 0 and n < 0:
        result = 1
        for i in range(n,m + 1):
            result *= i
        return result
    #Fall das N negativ ist
    if n < 0:
        return 0
    # Fall das M kleiner ist als N
    if m < n:
        return 1
    # Fakultät bei der N == 1
    if n == 1:
        result = 1
        for i in range(1, m + 1):
            result *= i
        return result
    result = 1
    # Normale Ausführung von n bis M
    for i in range(n, m + 1):
        result *= i
    return result




# Shortest Route Functions
def find_shortest_route(destinations: list) -> list:
    shortest_route = []
    shortest_length = float('inf') #Zuvor habe ich diese mit 0 zugewiesen und deshalb nie eine Liste zurückbekommen da keine kleiner als 0 sein kann. float('inf') behebt dieses Problem das das höchste Float festgelegt wird.

    routes = list(itertools.permutations(destinations))

    for r in routes:
        r_list = list(r)
        length = flight_distance_mult(r_list, 1.0)
        
        if length < shortest_length: # Wenn Länge kleiner der bisherigen kleinsten Länge
            shortest_length = length # dann schreibe Länge in kleinste Länge
            shortest_route = r_list  # und speicher die aktuelle Route als kürzeste ab#
        
    
    return shortest_route

#def find_shortest_route_x(destinations: list) -> list:
#    destinations.sort(key=itemgetter(0))
#    return destinations