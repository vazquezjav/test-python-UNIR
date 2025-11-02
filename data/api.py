from flask import Flask, jsonify
from calc import Calculator

app = Flask(__name__)

@app.errorhandler(TypeError)
def handle_type_error(error):
    response = {
        "error": str(error)
    }
    return jsonify(response), 400

@app.errorhandler(ValueError)
def handle_value_error(error):
    response = {
        "error": f"Entrada invalida: {error}. valores deben ser numericos"
    }
    return jsonify(response), 400

@app.errorhandler(404)
def resource_not_found(error):
    """Manejador para rutas no encontradas (404)."""
    response = {
        "error": "No encontrado, valida la URL."
    }
    return jsonify(response), 404


# --- Rutas de la API ---

def _get_result(result):
    """Formatear la respuesta JSON."""
    return jsonify({"result": result})

@app.route('/calc/add/<a>/<b>', methods=['GET'])
def add(a, b):
    result = Calculator.add(float(a), float(b))
    return _get_result(result)

@app.route('/calc/subtract/<a>/<b>', methods=['GET'])
def subtract(a, b):
    result = Calculator.subtract(float(a), float(b))
    return _get_result(result)

@app.route('/calc/multiply/<a>/<b>', methods=['GET'])
def multiply(a, b):
    result = Calculator.multiply(float(a), float(b))
    return _get_result(result)

@app.route('/calc/divide/<a>/<b>', methods=['GET'])
def divide(a, b):
    # El error de división por cero será capturado por el handle_type_error
    result = Calculator.divide(float(a), float(b))
    return _get_result(result)

@app.route('/calc/power/<a>/<b>', methods=['GET'])
def power(a, b):
    result = Calculator.power(float(a), float(b))
    return _get_result(result)

@app.route('/calc/sqrt/<a>', methods=['GET'])
def sqrt(a):
    result = Calculator.sqrt(float(a))
    return _get_result(result)

@app.route('/calc/log10/<a>', methods=['GET'])
def log10(a):
    result = Calculator.log10(float(a))
    return _get_result(result)

if __name__ == '__main__':
    app.run(debug=True)