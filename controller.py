import numpy as np
import math

class Controller:

    def target_waypoint(self, x, y, ld, waypoints):
        n = len(waypoints)
        
        pos_diff = waypoints - np.array([x, y])
        # calculates differences between each waypoint's
        # coordinate and vehicle position

        distances = np.linalg.norm(pos_diff, axis=1)
        # uses euclidean distance

        closest_index = np.argmin(distances)

        shifted = np.roll(distances, -closest_index)
        # the array is shifted so that the shortest
        # distance is at the beginning

        suitable = np.nonzero(shifted >= ld)[0]
        # as a result only indices of suitable distances
        # (equal or greater than lookahead distance) will
        # be stored in an array in order

        i = (closest_index + suitable[0]) % n
        # modulo ensures consistency

        return waypoints[i]

    def target_direction(self, target, x, y, yaw):
        # target is the result of identify_target_waypoint
        pos_diff = target - np.array([x,y])
        global_angle = math.atan2(pos_diff[1], pos_diff[0])

        alpha = (global_angle - yaw + np.pi) % (2 * np.pi) - np.pi
        # calculates the relative angle wrapped in range (-pi, pi)

        return alpha

    def steering_cmd(self, alpha, L, Ld):
        delta = math.atan2(2 * L * math.sin(alpha), Ld)
        return delta