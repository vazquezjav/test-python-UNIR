
import pytest
from calc import Calculator

# --- Pruebas de Éxito ---

def test_add():
    assert Calculator.add(1, 2) == 3
    assert Calculator.add(10.5, 5.5) == 16.0
    assert Calculator.add(-1, 1) == 0

def test_subtract():
    assert Calculator.subtract(10, 5) == 5
    assert Calculator.subtract(-1, 1) == -2
    assert Calculator.subtract(5.5, 0.5) == 5.0

def test_multiply():
    assert Calculator.multiply(10, 5) == 50
    assert Calculator.multiply(-1, 5) == -5
    assert Calculator.multiply(1.5, 2) == 3.0

def test_divide():
    assert Calculator.divide(10, 5) == 2
    assert Calculator.divide(5, 2) == 2.5
    assert Calculator.divide(-10, 2) == -5

def test_power():
    assert Calculator.power(2, 3) == 8
    assert Calculator.power(10, 0) == 1
    assert Calculator.power(4, 0.5) == 2
    assert Calculator.power(9, -1) == 1/9

def test_sqrt():
    assert Calculator.sqrt(4) == 2
    assert Calculator.sqrt(0) == 0
    assert Calculator.sqrt(144) == 12

def test_log10():
    assert Calculator.log10(100) == 2
    assert Calculator.log10(1) == 0
    assert Calculator.log10(1000) == 3

# --- Pruebas de Fallo (Errores) ---

def test_divide_by_zero():
    """Validar si el  divisor es 0."""
    with pytest.raises(TypeError, match="Division by zero"):
        Calculator.divide(10, 0)

def test_sqrt_negative():
    """Valida si es numero negativo."""
    with pytest.raises(TypeError, match="square root of a negative number"):
        Calculator.sqrt(-4)

def test_log10_zero():
    """Verifica logaritmo si el número es 0."""
    with pytest.raises(TypeError, match="non-positive number"):
        Calculator.log10(0)

def test_log10_negative():
    """Verifica que 'log10' si el número es negativo."""
    with pytest.raises(TypeError, match="non-positive number"):
        Calculator.log10(-10)

# def test_power_domain_error():
#     """Verifica que 'power' lanza TypeError en dominios inválidos."""
#     # Ejemplo 1: Raíz de un negativo
#     with pytest.raises(TypeError, match="Mathematical domain error"):
#         Calculator.power(-1, 0.5)

#     # Ejemplo 2: 0 elevado a una potencia negativa
#     with pytest.raises(TypeError, match="Mathematical domain error"):
#         Calculator.power(0, -1)