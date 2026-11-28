import vehicle as vh
import track as tr
import controller as ctrl

import numpy as np
import math
import matplotlib.pyplot as plt


X_ORIGIN = 0.0
Y_ORIGIN = 0.0
# initial position of the car on the xy axis

L = 1.6
# wheelbase in meters

LD = 3
# lookahead distance in meters

V = 5
# constant velocity of the car

DT = 0.05
# simulation time step in seconds

SD = 30
# simulation duration


def main():
    car = vh.Vehicle(X_ORIGIN, Y_ORIGIN, math.pi / 2, V, L)
    new_track = tr.Track(car)
    controller = ctrl.Controller()
    
    x_point, y_point = new_track.track_shape()
    waypoints = np.column_stack((x_point, y_point))
    # creates a numpy array with columns x and y

    trajectory = [(car.x, car.y)]

    segment_lengths = np.linalg.norm(np.roll(waypoints, -1, axis=0) - waypoints, axis=1)
    # calculates euclidean distance for every segment of the track
    
    lap_length = segment_lengths.sum()

    SD = lap_length / V
    # total simulation duration is calculated as distance over velocity

    for step in range(int(SD / DT)): 

        target = controller.target_waypoint(car.x, car.y, LD, waypoints)
        
        alpha = controller.target_direction(target, car.x, car.y, car.yaw)

        delta = controller.steering_cmd(alpha, L, LD)
        
        car.update(delta, DT)

        trajectory.append((car.x, car.y))

    trajectory = np.array(trajectory)
    # trajectory is turned into a numpy array
    # once its size is set

    errors = []
    for x, y in trajectory:
        d = np.linalg.norm(waypoints - np.array([x, y]), axis=1)
        # calculates magnitudes of vectors between the car
        # position and each waypoint

        errors.append(d.min())          
        # picks the shortest distance, so the closest point
        
    errors = np.array(errors)
    mean_error = errors.mean();
    print(f"Mean error: {mean_error:.3f} m")
    print(f"Max error:  {errors.max():.3f} m")
    print(f"Std deviation: {np.std(errors):.3f} m")

    plt.plot(waypoints[:, 0], waypoints[:, 1], "--", label="Reference track")
    # plots the reference track as a dashed line
     
    plt.plot(trajectory[:, 0], trajectory[:, 1], label="Vehicle trajectory")
    # plots the vehicle trajectory as a solid line

    plt.plot(trajectory[0, 0], trajectory[0, 1], "go", markersize=10, label="Start")
    plt.plot(trajectory[-1, 0], trajectory[-1, 1], "rx", markersize=10, label="End")
    # starting (green) and final (red) positions
    
    plt.axis("equal")
    # ensures all axis are scaled the same

    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.title(f"Pure Pursuit, v = {V} m/s, Ld = {LD} m, error = {mean_error:.2f} m")
    plt.legend()

    plt.savefig("trajectory.png")

    plt.show()

        
if __name__ == "__main__":
    main()
