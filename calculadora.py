"""
=============================================================
 FASE 2 — 🟢 GREEN: Calculadora implementada
 Todos los tests deben PASAR.
=============================================================
"""

import sys


MAX_ENTERO = sys.maxsize


class Calculadora:
    """Calculadora con operaciones básicas y validación de entradas."""


    def _validar_entradas(self, a, b):

        if a is None or b is None:
            raise TypeError("Los argumentos no pueden ser nulos (None).")

        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise ValueError(
                f"Se esperaban valores numéricos, pero se recibió: "
                f"a={type(a).__name__}, b={type(b).__name__}"
            )


    def _validar_desbordamiento(self, resultado):

        if isinstance(resultado, int) and abs(resultado) > MAX_ENTERO:
            raise OverflowError(
                f"El resultado {resultado} excede el rango máximo soportado ({MAX_ENTERO})."
            )


    def sumar(self, a, b):

        self._validar_entradas(a, b)
        resultado = a + b
        self._validar_desbordamiento(resultado)
        return resultado


    def restar(self, a, b):

        self._validar_entradas(a, b)
        resultado = a - b
        self._validar_desbordamiento(resultado)
        return resultado


    def multiplicar(self, a, b):

        self._validar_entradas(a, b)
        resultado = a * b
        self._validar_desbordamiento(resultado)
        return resultado


    def dividir(self, a, b):

        self._validar_entradas(a, b)

        if b == 0:
            raise ZeroDivisionError("No se puede dividir entre cero.")

        return a / b
