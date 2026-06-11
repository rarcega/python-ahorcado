import pytest
from ahorcado import normalizar, esta_completo, MAX_ERRORES


def test_normalizar_elimina_tildes():
    assert normalizar("á") == "a"
    assert normalizar("é") == "e"
    assert normalizar("ñ") == "n"
    assert normalizar("hábito") == "habito"


def test_normalizar_minusculas():
    assert normalizar("A") == "a"
    assert normalizar("HOLA") == "hola"


def test_esta_completo_vacio_letras():
    assert not esta_completo("hola mundo", set())


def test_esta_completo_solo_espacios():
    assert esta_completo("   ", set())


def test_esta_completo_todas_letras():
    assert esta_completo("hola", {"h", "o", "l", "a"})


def test_esta_completo_con_tildes():
    assert esta_completo("más vale", {"m", "a", "s", "v", "l", "e"})


def test_esta_completo_faltan_letras():
    assert not esta_completo("hola", {"h", "o"})


def test_max_errores():
    assert MAX_ERRORES == 6
