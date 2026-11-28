import math

class Vehicle:

    def __init__(self, x, y, yaw, v, L):
        self.x = x
        self.y = y
        self.yaw = yaw
        self.v = v
        self.L = L

    def update(self, delta, dt):
        x_new = self.x + self.v * math.cos(self.yaw) * dt
        y_new = self.y + self.v * math.sin(self.yaw) * dt
        yaw_new = self.yaw + (self.v / self.L) * math.tan(delta) * dt
            
        self.x = x_new
        self.y = y_new
        self.yaw = yaw_new
        # updates vehicle's parameters inside the function