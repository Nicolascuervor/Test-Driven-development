"""
=============================================================
 FASE 2 — 🟢 GREEN: Casos de prueba de la Calculadora
 Todos los tests deben PASAR.
=============================================================
"""

import sys
import unittest

from calculadora import Calculadora


class TestCalculadora(unittest.TestCase):
    """Casos de prueba para la calculadora con enfoque TDD."""


    def setUp(self):
        """Inicializa una instancia de Calculadora antes de cada test."""
        self.calc = Calculadora()


    # Caso de prueba 1: Suma con valores nulos
    def test_suma_con_valor_nulo(self):
        """Intentar sumar un valor None con un entero debe lanzar TypeError."""

        with self.assertRaises(TypeError):
            self.calc.sumar(None, 5)


    # Caso de prueba 2: Resta con caracteres de texto
    def test_resta_con_texto(self):
        """Intentar restar con letras en lugar de números debe lanzar ValueError."""

        with self.assertRaises(ValueError):
            self.calc.restar("a", 8)


    # Caso de prueba 3: Multiplicación con desbordamiento
    def test_multiplicacion_con_desbordamiento(self):
        """Multiplicar el valor máximo del sistema por 2 debe lanzar OverflowError."""

        with self.assertRaises(OverflowError):
            self.calc.multiplicar(sys.maxsize, 2)


    # Caso de prueba 4: División por cero
    def test_division_por_cero(self):
        """Dividir entre cero debe lanzar ZeroDivisionError."""

        with self.assertRaises(ZeroDivisionError):
            self.calc.dividir(10, 0)


if __name__ == "__main__":
    unittest.main()
