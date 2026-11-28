import math
import matplotlib.pyplot as plt

X_RADIUS = 15.0
# semi-major axis of the ellipse

Y_RADIUS = 10.0
# semi-minor axis of the ellipse

STEP = 3
# angle step for the track

class Track:

    def __init__(self, vehicle):
        self.x = vehicle.x - X_RADIUS
        self.y = vehicle.y

    def track_shape(self):
        x_coordinates = []
        y_coordinates = []
        alpha = 0
        while alpha < math.radians(360):
            x = self.x + X_RADIUS * math.cos(alpha)
            y = self.y + Y_RADIUS * math.sin(alpha)
            x_coordinates.append(x)
            y_coordinates.append(y)
            # the track is an elipse made out of points

            alpha += math.radians(STEP)
            # there will be 360 / 3 = 120 points

        x_coordinates.append(x_coordinates[0])
        y_coordinates.append(y_coordinates[0])
        # repeats the first point so the track is a closed loop

        return x_coordinates, y_coordinates

    def plot(self):
        plt.plot(*self.track_shape(), marker =  ".")
        # separates the x and y coordinates and sets
        # the track to be displayed in points

        plt.axis("equal")
        # scales both axis the same

        plt.show()

