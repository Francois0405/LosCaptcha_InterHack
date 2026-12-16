"""Offline unit coverage for routing math and the heuristic fallback."""

import unittest
from unittest.mock import patch

import damm.mapa as mapa


class RouteFallbackTests(unittest.TestCase):
    def test_haversine_uses_lon_lat_and_is_symmetric(self):
        a = [0.0, 0.0]
        b = [1.0, 0.0]
        distance = mapa.haversine_km_lonlat(a, b)
        self.assertAlmostEqual(distance, 111.195, places=2)
        self.assertAlmostEqual(distance, mapa.haversine_km_lonlat(b, a), places=8)
        self.assertEqual(mapa.haversine_km_lonlat(a, a), 0.0)

    def test_fallback_time_matrix_has_zero_diagonal_and_symmetric_estimates(self):
        coords = [[2.0, 41.0], [2.1, 41.0], [2.0, 41.1]]
        matrix = mapa.build_fallback_time_matrix(coords)
        self.assertEqual(len(matrix), 3)
        self.assertTrue(all(len(row) == 3 for row in matrix))
        for i in range(3):
            self.assertEqual(matrix[i][i], 0)
            for j in range(3):
                self.assertEqual(matrix[i][j], matrix[j][i])

    def test_osrm_failure_returns_empty_matrix_for_fallback(self):
        with patch("damm.mapa.get_json", side_effect=TimeoutError):
            result = mapa.get_osrm_time_matrix([[2.0, 41.0], [2.1, 41.0]])
        self.assertEqual(result, [])
        self.assertEqual(len(mapa.build_fallback_time_matrix([[2.0, 41.0], [2.1, 41.0]])), 2)

    def test_solver_fallback_returns_depot_client_depot_route(self):
        data = {
            "coords": [[2.0, 41.0], [2.1, 41.0]],
            "time_matrix": [[1, 10], [10, 1]],
            "service_time": [0, 5],
            "time_windows": [(480, 1200), (500, 900)],
            "demands": [0, 2],
            "nombres": ["ALMACÉN", "Sample stop"],
            "clientes": [{"id": "synthetic-1"}],
        }
        with patch.object(mapa, "ORTOOLS_AVAILABLE", False):
            route = mapa.solve_vrptw(data)
        self.assertEqual([stop["nombre"] for stop in route],
                         ["ALMACÉN", "Sample stop", "ALMACÉN (FIN)"])
        self.assertEqual(route[1]["llegada_minutos"], 500)


if __name__ == "__main__":
    unittest.main()
