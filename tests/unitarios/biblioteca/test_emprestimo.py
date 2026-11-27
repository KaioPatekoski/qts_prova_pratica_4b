# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================
from app.biblioteca.emprestimo import calcular_multa_atraso

def test_sem_atraso_retorna_zero():
    assert calcular_multa_atraso(0) == 0.0

def test_dias_negativos_retorna_zero():
    assert calcular_multa_atraso(-3) == 0.0

def test_atraso_leve_fronteira_inferior_1_dia():
    assert calcular_multa_atraso(1) == 1.5

def test_atraso_leve_4_dias():
    assert calcular_multa_atraso(4) == 6.0

def test_atraso_leve_fronteira_superior_7_dias():
    assert calcular_multa_atraso(7) == 10.5

def test_atraso_prolongado_fronteira_8_dias():
    assert calcular_multa_atraso(8) == 29.0

def test_atraso_prolongado_10_dias():
    assert calcular_multa_atraso(10) == 35.0


# Ciclo 2

def test_desconto_professor_4_dias():
    assert calcular_multa_atraso(4, "professor") == 3.0

def test_desconto_professor_10_dias():
    assert calcular_multa_atraso(10, "professor") == 17.5

def test_desconto_professor_com_espacos_e_maiusculas():
    assert calcular_multa_atraso(4, " Professor ") == 3.0
    assert calcular_multa_atraso(10, "PROFESSOR") == 17.5

def test_desconto_funcionario_10_dias():
    assert calcular_multa_atraso(10, "funcionario") == 28.0

def test_teto_maximo_para_aluno_com_atraso_muito_longo():
    assert calcular_multa_atraso(25, "aluno") == 60.0