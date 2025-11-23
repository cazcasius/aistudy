import itertools
from operator import itemgetter
from ufo_autopilot import flight_distance_mult
from ufo_autopilot import flight_distance

destinations = [(55.0,20.0),(-116.5, 95.0),(-10.0, -40.0),(-115.0, 95.0)]

# Tests in Prak3
# Shortest Route Function
#def find_shortest_route(destinations: list) -> list:
#    shortest_route = []
#    shortest_length = float('inf') #Zuvor habe ich diese mit 0 zugewiesen und deshalb nie eine Liste zurückbekommen da keine kleiner als 0 sein kann. float('inf') behebt dieses Problem.
#
#    routes = list(itertools.permutations(destinations))
#
#    for r in routes:
#        r_list = list(r)
#        length = flight_distance_mult(r_list, 1.0)
#        
#        if length < shortest_length: # Wenn Länge kleiner der bisherigen kleinsten Länge
#            shortest_length = length # dann schreibe Länge in kleinste Länge
#            shortest_route = r_list  # und speicher die aktuelle Route als kürzeste ab#
        
    
#    return shortest_route


#def find_shortest_route(destinations: list) -> list:
#    destinations.sort(key=itemgetter(0))
#    return destinations

#print(find_shortest_route(destinations))


    