import matplotlib.pyplot as plt
import math
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Rocket:
    dry_mass: float = 0.42
    propellant_mass: float = 0.08
    thrust: float = 15.0
    burn_time: float = 1.5
    drag_coefficient: float = 0.5
    diameter: float = 0.041
    launch_angle_degrees: float = 85.0

    @property
    def initial_mass(self):
        return self.dry_mass + self.propellant_mass

    @property
    def reference_area(self):
        radius = self.diameter / 2
        return math.pi * radius**2

@dataclass(frozen=True)
class Environment:
    gravity: float = 9.81
    sea_level_air_density: float = 1.225
    atmosphere_scale_height: float = 8500.0
    wind_speed: float = 0.0

def get_thrust_and_mass(time, rocket):
    if time < rocket.burn_time:
        current_thrust = rocket.thrust
        current_mass = rocket.initial_mass - (rocket.propellant_mass * (time / rocket.burn_time))
    else:
        current_thrust = 0.0
        current_mass = rocket.dry_mass

    return current_thrust, current_mass

def get_air_density(altitude, environment):
    altitude = max(0.0, altitude)

    current_air_density = environment.sea_level_air_density * math.exp(-altitude / environment.atmosphere_scale_height)

    return current_air_density

def simulate(rocket, environment, time_step=0.01, total_time=120.0):
    if total_time <= 0:
        raise ValueError("total_time must be positive.")

    if time_step <= 0:
        raise ValueError("time_step must be positive.")

    if rocket.dry_mass <= 0:
        raise ValueError("dry_mass must be positive.")

    if rocket.propellant_mass < 0:
        raise ValueError("propellant_mass cannot be negative.")

    if rocket.thrust < 0:
        raise ValueError("thrust cannot be negative.")

    if rocket.burn_time <= 0:
        raise ValueError("burn_time must be positive.")

    if rocket.drag_coefficient < 0:
        raise ValueError("drag_coefficient cannot be negative.")

    if rocket.diameter <= 0:
        raise ValueError("diameter must be positive.")

    if not 0 < rocket.launch_angle_degrees <= 90:
        raise ValueError("launch_angle_degrees must be between 0 and 90 degrees.")

    if environment.gravity <= 0:
        raise ValueError("gravity must be positive.")

    if environment.sea_level_air_density <= 0:
        raise ValueError("sea_level_air_density must be positive")

    if environment.atmosphere_scale_height <= 0:
        raise ValueError("atmosphere_scale_height must be positive.")

    time = 0.0
    x_position = 0.0
    altitude = 0.001

    x_velocity = 0.0
    y_velocity = 0.0
    velocity = 0.0

    launch_angle_radians = math.radians(rocket.launch_angle_degrees)

    history = {
        "time": [],
        "x_position": [],
        "altitude": [],
        "x_velocity": [],
        "y_velocity": [],
        "velocity": [],
        "acceleration": [],
        "mass": [],
        "thrust": [],
    }

    while time <= total_time and altitude >= 0:
        current_thrust, mass = get_thrust_and_mass(time, rocket)
        x_thrust = current_thrust * math.cos(launch_angle_radians)
        y_thrust = current_thrust * math.sin(launch_angle_radians)

        weight = mass * environment.gravity

        relative_x_velocity = x_velocity - environment.wind_speed
        relative_y_velocity = y_velocity

        relative_velocity = math.hypot(relative_x_velocity, relative_y_velocity)

        current_air_density = get_air_density(altitude, environment)

        drag_force = (0.5 * current_air_density * rocket.drag_coefficient * rocket.reference_area * relative_velocity **2)

        if relative_velocity > 0:
            x_drag = -drag_force * (relative_x_velocity / relative_velocity)
            y_drag = -drag_force * (relative_y_velocity / relative_velocity)
        else:
            x_drag = 0.0
            y_drag = 0.0

        x_force = x_thrust + x_drag
        y_force = y_thrust - weight + y_drag

        x_acceleration = x_force / mass
        y_acceleration = y_force / mass
        acceleration = math.hypot(x_acceleration, y_acceleration)

        x_velocity += x_acceleration * time_step
        y_velocity += y_acceleration * time_step
        velocity = math.hypot(x_velocity, y_velocity)


        x_position += x_velocity * time_step
        altitude += y_velocity * time_step
        time += time_step

        history["time"].append(time)
        history["altitude"].append(max(0.0, altitude))
        history["x_position"].append(x_position)
        history["x_velocity"].append(x_velocity)
        history["y_velocity"].append(y_velocity)
        history["velocity"].append(velocity)
        history["acceleration"].append(acceleration)
        history["mass"].append(mass)
        history["thrust"].append(current_thrust)

    return history

def summarize(results):
    stats = {
        "maximum_altitude": max(results["altitude"]),
        "time_to_apogee": results["time"][results["altitude"].index(max(results["altitude"]))],
        "flight_time": results["time"][-1],
        "downrange_distance": results["x_position"][-1],
        "maximum_velocity": max(results["velocity"]),
        "maximum_acceleration": max(results["acceleration"]),
    }

    return stats

def save_plots(results):
    plots_folder = Path("plots")
    plots_folder.mkdir(exist_ok=True)

    plt.figure(figsize=(8, 5))
    plt.plot(results["time"], results["altitude"])
    plt.xlabel("Time (seconds)")
    plt.ylabel("Altitude (meters)")
    plt.title("Altitude vs Time")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(plots_folder / "altitude_vs_time.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(results["x_position"], results["altitude"])
    plt.xlabel("Downrange Distance (meters)")
    plt.ylabel("Altitude (meters)")
    plt.title("Rocket Trajectory")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(plots_folder / "trajectory.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(results["time"], results["velocity"])
    plt.xlabel("Time (seconds)")
    plt.ylabel("Velocity (meters per second)")
    plt.title("Velocity vs Time")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(plots_folder / "velocity_vs_time.png", dpi=150)
    plt.close()

def main():
    rocket = Rocket()
    environment = Environment()

    history = simulate(rocket, environment)
    stats = summarize(history)
    save_plots(history)

    print(f"Maximum altitude: {stats['maximum_altitude']:.1f} meters")
    print(f"Time to apogee: {stats['time_to_apogee']:.2f} seconds")
    print(f"Total flight time: {stats['flight_time']:.2f} seconds")
    print(f"Downrange distance: {stats['downrange_distance']:.1f} meters")
    print(f"Maximum velocity: {stats['maximum_velocity']:.1f} meters per second")
    print(f"Maximum acceleration: {stats['maximum_acceleration']:.1f} meters per second squared")

if __name__ == "__main__":
    main()