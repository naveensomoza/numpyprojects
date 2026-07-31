import numpy as np
import matplotlib.pyplot as plt

class Planet():
    def __init__(self, eccentricity, mass, averagedist, name = ""):
        self.eccentricity = eccentricity
        self.mass = mass
        self.averagedist = averagedist
        self.name = name
    def orbit(self):
        e = self.eccentricity
        m = self.mass
        a = self.averagedist
        g = (6.67 * 10**-11) * (1.989 * 10**30)
        dtheta = 0.01
        theta = 0
        x_points = []
        y_points = []
        while (theta < 2 * np.pi):
            rr = ((a*(1-e**2))/(1+(e*np.cos(theta))))
            rr * np.cos(theta)
            y = rr *  np.sin(theta)
            theta += dtheta
            x_points.append(rr * np.cos(theta))
            y_points.append(rr * np.sin(theta))
        return x_points, y_points
def main():
    plt.plot(0,0, "oc", label = "sun")
    planets = [
        Planet(0.2056, 0.33011e24, 57.91e9, "mercury"),
        Planet(0.0067, 4.8675e24, 108.21e9, "venus"),
        Planet(0.0167, 5.9722e24, 149.60e9, "earth"),
        Planet(0.0935, 0.64171e24, 227.92e9, "mars"),
        Planet(0.0489, 1898.13e24, 778.57e9, "jupiter"),
        Planet(0.0565, 568.34e24, 1433.53e9, "saturn"),
        Planet(0.0463, 86.813e24, 2872.46e9, "uranus"),
        Planet(0.0095, 102.413e24, 4495.06e9, "neptune")
    ]
    for planet in planets:
        x,y = planet.orbit()
        plt.plot(x,y, linewidth=1)
    plt.gca().set_aspect("equal")
    plt.show()

main()