# Vehicle Simulator: Pure Pursuit Path Following

A simple 2D vehicle simulator in Python. A car modelled with the
kinematic bicycle model follows an elliptical reference track using a
Pure Pursuit steering controller.

## Project structure

```
vehicle-simulator/
├── main.py           # sets parameters, runs the simulation, plots results
├── vehicle.py        # Vehicle class: kinematic bicycle model
├── controller.py     # Controller class: Pure Pursuit steering
├── track.py          # Track class: elliptical reference trajectory
├── requirements.txt
└── README.md
```

## Installation

Requires Python 3.

```bash
git clone <repository-url>
cd vehicle-simulator
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running

```bash
python main.py
```

This prints the mean tracking error, opens a plot of the reference track and
the vehicle trajectory, and saves it as `trajectory.png`.

## How it works

**Vehicle model.** The car's state is its position (x, y), heading (yaw),
speed (v) and wheelbase (L). Each time step it is updated with:

```
x = x + v * cos(yaw) * dt
y = y + v * sin(yaw) * dt
yaw = yaw + (v / L) * tan(delta) * dt
```

**Track.** An ellipse (15 m by 10 m semi-axes) stored as (x, y) waypoints
every 3°, starting at the car's initial position.

**Controller.** Each step, Pure Pursuit finds the closest waypoint, then the
first waypoint ahead of it at least the lookahead distance away (wrapping
around the end of the lap). It computes the angle `alpha` between the car's
heading and that target, and steers with:

```
delta = atan2(2 * L * sin(alpha), Ld)
```

**Evaluation.** Mean tracking error is the average distance from each
simulated vehicle position to the nearest point on the reference track.

## Parameters

| Parameter           | Value                         |
|---------------------|-------------------------------|
| Time step           | 0.05 s                        |
| Vehicle speed       | 5 m/s                         |
| Wheelbase           | 1.6 m                         |
| Lookahead distance  | 3 m                           |
| Simulation duration | one lap (lap length / speed)  |

The duration was changed from the suggested 30 s to exactly one lap, so the
run ends where it started.

## Results

![Reference vs actual trajectory](trajectory.png)

**Mean tracking error at default settings:** 0.17 m.

**How closely did the vehicle follow the track?** The car was typically 12 cm off (mean error = 0.17 m), fairly consistently (SD = 0.1 m), and never more than 38 cm (max = 0.38 m). 

**Effect of increasing speed:** The trajectory line is less accurate to the track and doesn't close.

**Effect of changing lookahead distance:** The greater the distance, the less accurate the trajectory line, namely, the less intersection between thw two.

## Limitations

- Kinematic model only: no tyre slip, mass, or forces, so it is unrealistic at high speed.
- Constant speed; no speed control or braking.
- No steering angle limit or steering delay.
- Perfect knowledge of position and the track; no sensor noise.
- Lookahead point snaps to the nearest waypoint instead of interpolating between them.

## Difficulties encountered

Closing the reference track. Finding a suitable simulation duration.