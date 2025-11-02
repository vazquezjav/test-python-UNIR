
import pytest
from api import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# --- Pruebas de Éxito (HTTP 200) ---

def test_api_add(client):
    response = client.get('/calc/add/10/5')
    assert response.status_code == 200
    assert response.json == {"result": 15.0}

def test_api_subtract(client):
    response = client.get('/calc/subtract/10/5')
    assert response.status_code == 200
    assert response.json == {"result": 5.0}

def test_api_multiply(client):
    response = client.get('/calc/multiply/10/5')
    assert response.status_code == 200
    assert response.json == {"result": 50.0}

def test_api_divide(client):
    response = client.get('/calc/divide/10/5')
    assert response.status_code == 200
    assert response.json == {"result": 2.0}

def test_api_power(client):
    response = client.get('/calc/power/2/3')
    assert response.status_code == 200
    assert response.json == {"result": 8.0}

def test_api_sqrt(client):
    response = client.get('/calc/sqrt/16')
    assert response.status_code == 200
    assert response.json == {"result": 4.0}

def test_api_log10(client):
    response = client.get('/calc/log10/100')
    assert response.status_code == 200
    assert response.json == {"result": 2.0}

# --- Pruebas de Fallo (HTTP 400) ---

def test_api_divide_by_zero(client):
    """división por cero."""
    response = client.get('/calc/divide/10/0')
    assert response.status_code == 400
    assert "error" in response.json
    assert "Division para cero" in response.json["error"]

def test_api_sqrt_negative(client):
    """raíz cuadrada de un negativo."""
    response = client.get('/calc/sqrt/-4')
    assert response.status_code == 400
    assert "error" in response.json
    assert "Raiz cuadrada negativa" in response.json["error"]

def test_api_log10_negative(client):
    """Logaritmo de un negativo."""
    response = client.get('/calc/log10/-1')
    assert response.status_code == 400
    assert "error" in response.json
    assert "Error logaritmo negativo" in response.json["error"]

def test_api_log10_zero(client):
    """logaritmo de cero."""
    response = client.get('/calc/log10/0')
    assert response.status_code == 400
    assert "error" in response.json
    assert "Error logaritomo cero" in response.json["error"]

def test_api_invalid_input(client):
    """entrada no numérica."""
    response = client.get('/calc/add/foo/bar')
    assert response.status_code == 400
    assert "error" in response.json
    assert "Dato invalido" in response.json["error"]

def test_api_not_found(client):
    """Prueba una ruta que no existe."""
    response = client.get('/calc/nonexistent/1/2')
    assert response.status_code == 404
    assert "error" in response.json
    assert "Dato no encontrado" in response.json["error"]