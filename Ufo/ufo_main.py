from ufosim3_2_9q import UfoSim
from ufo_autopilot import flight_distance_mult
from ufo_autopilot import fly_to
from ufo_routing import fac
from ufo_routing import find_shortest_route
from ufo_protocol import plot_protocol

# Input deactivated for Praktikum 3
#x = input("Enter destination x (m): ")
#y = input("Enter destination y (m): ")
#z = input("Enter altitude z (m): ")

destinations = [(55.0, 22.0), (-115.0, 95.0), (-10.0, -40.0)]
startpoint = (0.0, 0.0)
z = 20.0

# Calculate possible permutations of the destinations.
print(fac(len(destinations), 1))

destinations = find_shortest_route(destinations)


# The simulation is created and started.
sim = UfoSim()
speedup = 5
scaling = 5
sim.start(speedup, scaling, destinations)

# Insert the console output of the calculated distance here.
calcdistance = flight_distance_mult(destinations, float(z))
print("Calculated flight distance: ", calcdistance, " m")

# Fly the ufo to the destinations, then return to startpoint.
for i in range(len(destinations)):
    single_input = destinations[i]
    fly_to(sim, single_input, float(z))
    i = i + 1
fly_to(sim, startpoint, float(z))

# Insert the console output of the actual flown distance here.
flowndistance = sim.get_dist()
print("Actual flown distance: ", flowndistance, " m")

# Terminate the simulation.
sim.terminate()

#Plots
plot_protocol()