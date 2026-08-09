# Rocket Trajectory Simulator

A beginner-friendly 2D model rocket trajectory simulator I wrote in Python.

This project numerically simulates a model rocket's flight from launch until ground impact. It models powered ascent, variable rocket mass, gravity, drag, atmospheric density changes with altitude, and horizontal wind.

My goal for this project was to apply physics and programming concepts to an aerospace-related problem while learning how to structure, test, and document an engineering simulation.

## Features

* Two-dimensional rocket motion
* Variable mass as propellant burns
* Powered ascent with configurable thrust and burn time
* Quadratic aerodynamic drag
* Altitude-dependent atmospheric density
* Horizontal wind
* Adjustable launch angle
* Input validation
* Flight statistics
* Automated tests
* Generated flight plots

## Example Output

Running the simulator prints statistics such as:

Maximum altitude: ...
Time to apogee: ...
Total flight time: ...
Downrange distance: ...
Maximum velocity: ...
Maximum acceleration: ...


The exact values depend on the rocket and environment parameters.

## Visualizations

### Rocket Trajectory

![Rocket Trajectory](plots/trajectory.png)

### Altitude vs Time

![Altitude vs Time](plots/altitude_vs_time.png)

### Velocity vs Time

![Velocity vs Time](plots/velocity_vs_time.png)

## Physics Model

The simulator calculates the forces acting on the rocket at each time step and uses Newton's second law to determine acceleration.

The main forces modeled are:

* thrust
* gravity
* aerodynamic drag

### Variable Mass

While the motor is burning, the rocket's mass decreases as propellant is consumed.

The simulator assumes propellant is burned at a constant rate during the motor burn.

### Aerodynamic Drag

Drag is calculated using the standard quadratic drag relationship:


Drag = 0.5 * air density * drag coefficient * reference area * relative velocity^2


The drag force always acts opposite the rocket's motion relative to the surrounding air.

The rocket's frontal reference area is calculated from its diameter.

### Atmospheric Density

Air density decreases with altitude using a simplified exponential atmosphere model.

This allows the simulator to reduce aerodynamic drag as the rocket climbs into thinner air.

### Wind

Horizontal wind is included by calculating the rocket's velocity relative to the surrounding air rather than using only its velocity relative to the ground.

### Numerical Integration

The simulation advances in small time steps.

At each step it:

1. Calculates the rocket's current thrust and mass.
2. Calculates thrust, gravity, and drag forces.
3. Calculates horizontal and vertical acceleration.
4. Updates horizontal and vertical velocity.
5. Updates the rocket's position.
6. Stores the new flight data.

## Default Rocket Parameters

The default simulation uses:

Dry mass:             0.42 kg
Propellant mass:      0.08 kg
Average thrust:       15.0 N
Burn time:            1.5 s
Drag coefficient:     0.5
Diameter:             0.041 m
Launch angle:         85 degrees

The default environment uses:

Gravity:                   9.81 m/s^2
Sea-level air density:     1.225 kg/m^3
Atmosphere scale height:   8500 m
Wind speed:                0 m/s

These values can be changed by creating different `Rocket` and `Environment` objects.

## Project Structure

rocket-trajectory-simulator/
- plots/
    - altitude_vs_time.png
    - trajectory.png
    - velocity_vs_time.png
- .gitignore
- LICENSE
- README.md
- requirements.txt
- rocket_simulator.py
- test_simulator.py

## Installation

### 1. Clone the repository

git clone https://github.com/arjunaitip/rocket-trajectory-simulator.git
cd rocket-trajectory-simulator

### 2. Create a virtual environment

On Windows:

python -m venv .venv
.venv\Scripts\Activate.ps1

### 3. Install dependencies

pip install -r requirements.txt

## Running the Simulator

Run:

python rocket_simulator.py

The program will print the main flight statistics and save three plots inside the `plots` folder.

## Running the Tests

Run:

python -m unittest -v

The test suite checks several parts of the simulator, including:

* atmospheric density decreases with altitude
* the rocket reaches a positive altitude
* recorded flight data has consistent lengths
* stored altitude never goes below zero
* rocket mass reaches dry mass after motor burnout
* invalid simulation time steps raise an error

## Model Assumptions and Limitations

This is a simplified educational simulation rather than a high-fidelity flight dynamics model.

Current assumptions include:

* thrust is constant during the motor burn
* thrust direction remains fixed at the selected launch angle
* propellant burns at a constant rate
* drag coefficient remains constant
* the rocket is treated as a point mass
* aerodynamic lift is not modeled
* rocket rotation and attitude dynamics are not modeled
* aerodynamic stability and weathercocking are not modeled
* launch rail dynamics are not modeled
* parachute deployment and recovery are not modeled

Because of these assumptions, the simulator should not be used for real-world launch safety, certification, or flight prediction.

## Possible Future Improvements

Future versions could include:

* parachute deployment and descent
* launch rail dynamics
* varying drag coefficient
* comparison with real flight data
* additional numerical integration methods
* user-defined rocket configurations

## What I Learned

Through this project, I practiced:

* organizing Python code with functions and dataclasses
* breaking forces into horizontal and vertical components
* modeling aerodynamic drag
* modeling changing rocket mass
* using numerical integration to simulate motion
* generating plots with Matplotlib
* writing automated tests
* documenting a technical project for GitHub

## Disclaimer

This project is intended for educational purposes only. It is a simplified model and should not be used to make real-world rocket launch or safety decisions.

## License

This project is licensed under the MIT License.