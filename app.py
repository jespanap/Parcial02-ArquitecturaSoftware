from flask import Flask, jsonify, request
import math

app = Flask(__name__)

def calcular_factorial(n):
    """Calcula el factorial de un número"""
    if n < 0:
        return None
    elif n == 0:
        return 1
    else:
        return math.factorial(n)

def es_par(numero):
    """Determina si un número es par o impar"""
    return "par" if numero % 2 == 0 else "impar"

@app.route('/factorial/<int:numero>', methods=['GET'])
@app.route('/factorial/', methods=['GET'])
def calcular_factorial_endpoint(numero=None):
    """
    Endpoint principal que recibe un número por URL
    y devuelve el número, su factorial y si es par o impar
    """
    try:
        # Si no se proporciona número en la URL, buscar en parámetros query
        if numero is None:
            numero_str = request.args.get('numero')
            if numero_str is None:
                return jsonify({
                    "error": "No se proporcionó ningún número",
                    "uso_correcto": "Use /factorial/<numero> o /factorial/?numero=<valor>"
                }), 400
            
            try:
                numero = int(numero_str)
            except ValueError:
                return jsonify({
                    "error": "El parámetro debe ser un número entero"
                }), 400
        
        # Verificar que el número no sea negativo
        if numero < 0:
            return jsonify({
                "error": "No se puede calcular el factorial de números negativos"
            }), 400
        
        # Calcular el factorial
        factorial_resultado = calcular_factorial(numero)
        
        # Determinar si es par o impar (para el factorial)
        par_impar = es_par(factorial_resultado)
        
        # Construir respuesta JSON
        respuesta = {
            "numero_recibido": numero,
            "factorial": factorial_resultado,
            "par_impar": par_impar
        }
        
        return jsonify(respuesta)
    
    except Exception as e:
        return jsonify({
            "error": f"Error interno del servidor: {str(e)}"
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint para verificar que el servicio está funcionando"""
    return jsonify({"status": "ok", "message": "Servicio funcionando correctamente"})

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "mensaje": "Este es el home",
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)