import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_health_check_status_code(client):
    response = client.get('/health')
    assert response.status_code == 200

#MODO CERTO RESULTADO VERDE
def test_health_check_aluno_id(client):
    response = client.get('/health')
    data = response.get_json()
    assert data["status"] == "healthy"
    # Validação da regra de autenticidade (aluno-7453)
    assert data["aluno_id"] == "aluno-7453"
    assert response.headers.get("X-Aluno-ID") == "aluno-7453"

# #O MESMO DE CIMA COM FALHA RESULTADO VERMELHO
# def test_health_check_aluno_id(client):
#     response = client.get('/health')
#     data = response.get_json()
#     assert data["status"] == "healthy"
#     # Validação da regra de autenticidade (aluno-7453)
#     assert data["aluno\_id"] == "aluno-0000" # Força o erro de teste O CERTO E O DE BAIXO
#     # assert data["aluno_id"] == "aluno-7453"
#     assert data["aluno_id"] == "aluno-7453"
#     assert response.headers.get("X-Aluno-ID") == "aluno-7453"

def test_sensor_put_invalido(client):
    # Validação do retorno HTTP 400 Bad Request
    response = client.put('/sensor', json={"device_id": "device-7453"})
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data
    assert data["aluno_id"] == "aluno-7453"
