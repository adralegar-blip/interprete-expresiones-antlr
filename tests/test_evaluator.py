import pytest

from expr import Evaluator, evaluate
from expr.evaluator import ExprSyntaxError


def run(src):
    out = []
    evaluate(src, out=out.append)
    return out


def test_precedencia():
    assert run("2 + 3 * 4") == [14]
    assert run("(2 + 3) * 4") == [20]


def test_potencia_asociativa_por_la_derecha():
    assert run("2 ^ 3 ^ 2") == [512]


def test_menos_unario():
    assert run("-2 ^ 2") == [-4]
    assert run("-(1 - 4)") == [3]


def test_variables_y_print():
    assert run("a = 5\nb = 10\nprint a + b * 2") == [25]


def test_floats_y_division():
    assert run("x = 3.5\ny = x ^ 2\nprint y / 2") == [6.125]


def test_variable_no_definida():
    with pytest.raises(NameError):
        run("q + 1")


def test_division_por_cero():
    with pytest.raises(ZeroDivisionError):
        run("1 / 0")


def test_error_sintactico():
    with pytest.raises(ExprSyntaxError):
        run("2 + * 3")


def test_memoria_persistente_en_repl():
    ev = Evaluator(out=lambda v: None)
    ev.run("a = 2")
    assert ev.run("a * 21") == 42
