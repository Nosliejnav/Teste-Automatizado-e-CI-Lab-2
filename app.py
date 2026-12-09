from flask import Flask, jsonify, request

app = Flask(__name__)

# Identificador conforme regra do curso (4 últimos dígitos)
ALUNO_ID = "aluno-7453"


@app.route('/health', methods=['GET'])
def health_check():
    response = jsonify({
        "status": "healthy",
        "aluno_id": ALUNO_ID
    })
    response.headers["X-Aluno-ID"] = ALUNO_ID
    return response, 200


@app.route('/sensor', methods=['PUT'])
def update_sensor():
    data = request.get_json(silent=True) or {}

    # Validação obrigatória do campo 'nome'
    if "nome" not in data or not data["nome"]:
        response = jsonify({
            "error": "Bad Request: O campo 'nome' e obrigatorio.",
            "aluno_id": ALUNO_ID
        })
        response.headers["X-Aluno-ID"] = ALUNO_ID
        return response, 400

    response = jsonify({
        "message": "Sensor atualizado com sucesso!",
        "nome": data["nome"],
        "aluno_id": ALUNO_ID
    })
    response.headers["X-Aluno-ID"] = ALUNO_ID
    return response, 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
