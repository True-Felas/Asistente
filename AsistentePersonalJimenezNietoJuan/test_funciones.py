import unittest
import funciones as f


class FuncionesTests(unittest.TestCase):
    def test_compra(self) -> None:
        self.assertEqual(f.calcular_compra(100, 50, descuento=10, iva=20), (150, 15, 162))
        with self.assertRaises(ValueError):
            f.calcular_compra()

    def test_presupuesto_y_reparto(self) -> None:
        self.assertEqual(f.resumir_presupuesto(200, [50, 25]), (75, 125, 37.5))
        self.assertEqual(f.repartir_cuenta(100, 3), (33.33, 0.01))

    def test_estadisticas(self) -> None:
        with self.assertRaises(ValueError):
            f.calcular_estadisticas([])
        self.assertEqual(f.calcular_estadisticas([-4, 2, 5]), (-4, 5, 1))

    def test_inventario(self) -> None:
        productos: dict[str, dict[str, float | int]] = {}
        f.registrar_producto(productos, "Taza", 4.5, 3)
        self.assertEqual(f.actualizar_stock(productos, "taza", -2), 1)
        with self.assertRaises(ValueError):
            f.actualizar_stock(productos, "Taza", -2)

    def test_recursividad(self) -> None:
        self.assertEqual(f.factorial_recursivo(0), 1)
        self.assertEqual(f.fibonacci_recursivo(0), 0)
        self.assertEqual(f.fibonacci_recursivo(8), 21)
        self.assertEqual(f.mcd_recursivo(48, 18), 6)


if __name__ == "__main__":
    unittest.main()
