import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

PREY_GROWTH_RATE = 0.2
PREDATION_RATE = 0.02
PREDATOR_GROWTH_RATE = 0.01
PREDATOR_DEATH_RATE = 0.1
INITIAL_PREY = 60
INITIAL_PREDATORS = 20

START_TIME = 0
END_TIME = 200
POINTS = 1000

def population_change(current, t):
    """Defines how populations change each day"""
    prey, predators = current
   
    prey_change = PREY_GROWTH_RATE * prey - PREDATION_RATE * prey * predators
    
    predator_change = PREDATOR_GROWTH_RATE * prey * predators - PREDATOR_DEATH_RATE * predators
    
    return [prey_change, predator_change]


time_points = np.linspace(START_TIME, END_TIME, POINTS)

starting_populations = [INITIAL_PREY, INITIAL_PREDATORS]

results = odeint(population_change, starting_populations, time_points)
prey_pop, predator_pop = results.T

plt.figure(figsize=(12, 6))
plt.title("Predator and Prey Population Changes Over Time")
plt.xlabel("Time (days)")
plt.ylabel("Population Size")

plt.plot(time_points, prey_pop, label="Prey (Rabbits)", color="blue")

plt.plot(time_points, predator_pop, label="Predators (Foxes)", color="red")

plt.legend()
plt.grid(True, linestyle="--", alpha=0.7)
plt.show()