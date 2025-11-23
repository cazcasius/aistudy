from ufosim3_2_9q import UfoSim
import math
import time
# The simulation is created and started with a speedup, a view with scaling 10 
# and the target (20.0, 20.0).
sim = UfoSim()
speedup = 5
scaling = 10
destinations = [(20.0, 20.0)]
sim.start(speedup, scaling, destinations)
# The following code flies the Ufo to position (20, 20, 0).
# The ufo flies vertically upwards at 10 km/h.
print("takeoff with 10 km/h to alt 10 m...")
sim.set_i(90)
sim.request_delta_v(10)
# Before reaching altitude 8m, the ufo brakes to 1 km/h.
# The loop waits briefly before the loop condition is checked again. 
# For greater speedup, the wait time is shorter.
while sim.get_z() < 8:
    time.sleep(0.1/speedup)
print("...slow down to 1 km/h... ")
sim.request_delta_v(-9)
# When the ufo reches altitude 9.95m, it stops and aligns itself horizontally.
while sim.get_z() < 9.95:
    time.sleep(0.1/speedup)
print("...stop and turn horizontal")
sim.request_delta_v(-1)
sim.set_i(0)
# We continue toward 45 degrees.
# The distance to be flown is the square root of 20 * 20 + 20 * 20.
sim.set_d(45)
dist = sim.get_dist() + math.sqrt(20 * 20 + 20 * 20)
# The ufo accelerates to 15 km/h.
print("go " + str(45) + " deg with 15 km/h...")
sim.request_delta_v(15)
# When the vertical distance to the destination is 4 m, the ufo brakes to 1 km/h.
while dist - sim.get_dist() > 4:
    time.sleep(0.1/speedup)
print("...slow down to 1 km/h... ")
8
sim.request_delta_v(-14)
# When the vertical distance to the destination is 0.05 m, the ufo stops.
while dist - sim.get_dist() > 0.05:
    time.sleep(0.1/speedup)
print("...stop")
sim.request_delta_v(-1)
# The ufo flies vertically downwards at 10 km/h.
print("landing with 10 km/h")
sim.set_i(-90)
sim.request_delta_v(10)
# When the altitude reaches 3 m, the ufo brakes to 1 km/h.
while sim.get_z() > 3:
    time.sleep(0.1/speedup)
print("...slow down to 1 km/h...")
sim.request_delta_v(-9)
# The ufo has landed when the altitude is less than or equal to 0.
while sim.get_z() > 0:
    time.sleep(0.1/speedup)
print("...happily landed")
# Terminate the simulation
sim.terminate()
