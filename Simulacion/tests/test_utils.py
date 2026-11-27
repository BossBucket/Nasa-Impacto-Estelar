import unittest

import utils


class TestImpactPhysics(unittest.TestCase):
    def test_calculate_impact_energy_invalid_inputs_return_zero(self):
        self.assertEqual(utils.calculate_impact_energy(0, 20, 3000), 0)
        self.assertEqual(utils.calculate_impact_energy(100, 0, 3000), 0)
        self.assertEqual(utils.calculate_impact_energy(100, 20, -500), 0)

    def test_calculate_impact_energy_positive_and_monotonic(self):
        small = utils.calculate_impact_energy(100, 20, 3000)
        large = utils.calculate_impact_energy(200, 20, 3000)
        faster = utils.calculate_impact_energy(100, 40, 3000)

        self.assertGreater(small, 0)
        # Doubling diameter scales volume (and energy) by 2^3 = 8
        self.assertAlmostEqual(large / small, 8.0, places=5)
        # Doubling velocity scales energy by 2^2 = 4
        self.assertAlmostEqual(faster / small, 4.0, places=5)

    def test_calculate_crater_diameter(self):
        self.assertEqual(utils.calculate_crater_diameter(0), 0)
        self.assertEqual(utils.calculate_crater_diameter(-10), 0)

        d1 = utils.calculate_crater_diameter(10)
        d2 = utils.calculate_crater_diameter(1000)
        self.assertGreater(d1, 0)
        self.assertGreater(d2, d1)


if __name__ == "__main__":
    unittest.main()
