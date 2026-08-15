import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.integrate import solve_ivp

class Doublepen:
    def __init__(self, theta1, theta2, l1, l2, m1, m2, omega1, omega2):
        self.theta1 = np.radians(theta1)
        self.theta2 = np.radians(theta2)
        self.l1 = l1
        self.l2 = l2
        self.m1 = m1
        self.m2 = m2
        self.omega1 = omega1
        self.omega2 = omega2
        self.g = 9.81

    def derivatives(self, t, state):

        theta1, theta2, omega1, omega2 = state

        delta = theta2 - theta1
        

        alpha1 = (
            self.m2 * self.g * np.sin(theta2) * np.cos(delta)
            + self.m2 * np.sin(delta) * (
            self.l1 * omega1**2 * np.cos(delta)
            + self.l2 * omega2**2
            )
            - (self.m1 + self.m2) * self.g * np.sin(theta1)
            ) / (
            self.l1 * (self.m1 + self.m2 * np.sin(delta)**2)
            )        
                
        alpha2 = (
            (self.m1 + self.m2) * (
            - self.l1 * omega1**2 * np.sin(delta)
            - self.g * np.sin(theta2)
            + self.g * np.sin(theta1) * np.cos(delta)
            )
            + -(self.m2 * self.l2 * omega2**2 * np.sin(delta) * np.cos(delta))
            ) / (
            self.l2 * (self.m1 + self.m2 * np.sin(delta)**2)
            )
        
        return [omega1, omega2, alpha1, alpha2]
    
    def solve(self,t):
        y0 = [
            self.theta1,
            self.theta2,
            self.omega1,
            self.omega2
        ]
        

        sol = solve_ivp(self.derivatives,(0,t), y0, method = "RK45", max_step = 0.001)

        return sol

    def animate(self, sol):
        plt.ion()
        fig, ax = plt.subplots(figsize=(6,6))    

        theta1s = sol.y[0]
        theta2s = sol.y[1]
        
        trailx = []
        traily = []
        for frame in range(0,len(theta1s),10):
            theta1 = theta1s[frame]
            theta2 = theta2s[frame]
            x1 = self.l1 * np.sin(theta1)
            y1 = -self.l1 * np.cos(theta1)

            x2 = x1 + self.l2 * np.sin(theta2)
            y2 = y1 - self.l2 * np.cos(theta2)
            
            ax.clear()
            ax.set_xlim(- (self.l1 + self.l2) * 1.1 , (self.l1 + self.l2) * 1.1)
            ax.set_ylim(- (self.l1 + self.l2) * 1.1 , (self.l1 + self.l2) * 1.1)
            ax.set_aspect('equal')
            ax.grid(True)
            trailx.append(x2)
            traily.append(y2)
            plt.plot([0, x1], [0, y1], 'ro-') #pendulum 1
            plt.plot([x1, x2], [y1, y2], 'bo-') #pendulum 2
            plt.plot(trailx, traily, linewidth =1) #trail
            plt.draw()
            plt.pause((sol.t[frame+1] - sol.t[frame])/10)
        
        
        plt.ioff()
        plt.show()

        return sol

def main():
    theta1, theta2, l1, l2, m1, m2, omega1, omega2 = (180, 90, 1, 1, 1, 1, 0, 0)
    doublepen = Doublepen(theta1, theta2, l1, l2, m1, m2, omega1, omega2)
    doublepen.animate(doublepen.solve(10))

if __name__ == "__main__":
    main()    
    