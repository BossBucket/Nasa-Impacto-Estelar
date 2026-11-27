import unittest

from Controllers import calculos


class TestCalculosController(unittest.TestCase):
    def test_listameteoros_returns_non_empty_list(self):
        names = calculos.Listameteoros()
        self.assertIsInstance(names, list)
        self.assertGreater(len(names), 0)
        self.assertIn("433 Eros A898 PA", names)

    def test_lookup_functions_match_and_handle_missing(self):
        target = "433 Eros A898 PA"
        info = calculos.infoasteroide(target)
        vel = calculos.velocidad(target)
        all_data = calculos.todos(target)

        self.assertIsNotNone(info)
        self.assertEqual(info["name"], target)
        self.assertEqual(info, vel)
        self.assertEqual(info, all_data)

        self.assertIsNone(calculos.infoasteroide("NON_EXISTENT_NEO"))
        self.assertIsNone(calculos.infoasteroide(None))

    def test_top_impacto_sorted_descending(self):
        top5 = calculos.top_impacto(5)
        self.assertIsInstance(top5, list)
        self.assertEqual(len(top5), 5)
        energies = [
            neo.get("impact_stats", {}).get("energy_megatons", 0)
            for neo in top5
        ]
        self.assertEqual(energies, sorted(energies, reverse=True))


if __name__ == "__main__":
    unittest.main()
