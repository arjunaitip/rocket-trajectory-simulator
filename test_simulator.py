import unittest

from rocket_simulator import Environment, Rocket, get_air_density, get_thrust_and_mass, simulate, summarize

class RocketSimulatorTests(unittest.TestCase):
    def test_air_density_decreases_with_altitude(self):
        environment = Environment()
        self.assertGreater(get_air_density(0.0, environment), get_air_density(5000.0, environment))

    def test_simulation_returns_positive_apogee(self):
        results = simulate(Rocket(), Environment())
        stats = summarize(results)

        self.assertGreater(stats["maximum_altitude"], 1.0)
        self.assertGreater(stats["flight_time"], 1.0)

    def test_history_lists_have_matching_lengths(self):
        results = simulate(Rocket(), Environment())
        lengths = {len(values) for values in results.values()}

        self.assertEqual(len(lengths), 1)

    def test_altitude_never_recorded_below_ground(self):
        results = simulate(Rocket(), Environment())
        self.assertTrue(all(altitude >= 0.0 for altitude in results["altitude"]))

    def test_mass_reaches_dry_mass_after_burnout(self):
        rocket = Rocket()
        thrust, mass = get_thrust_and_mass(rocket.burn_time, rocket)

        self.assertEqual(thrust, 0.0)
        self.assertEqual(mass, rocket.dry_mass)

    def test_invalid_time_step_raises_error(self):
        with self.assertRaises(ValueError):
            simulate(Rocket(), Environment(), time_step=0.0)

if __name__ == "__main__":
    unittest.main()