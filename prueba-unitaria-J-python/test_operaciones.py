from operaciones import operacion_x, operacion_y

def test_operacion_x_valores_positivos():
    assert operacion_x(2, 3) == 6  

def test_operacion_x_con_negativos():
    assert operacion_x(-1, 1) == -1  

def test_operacion_x_con_ceros():
    assert operacion_x(0, 5) == 0  

def test_operacion_y_valores_positivos():
    assert operacion_y(10, 5) == 5

def test_operacion_y_con_negativos():
    assert operacion_y(-10, 5) == -15

def test_operacion_y_con_ceros():
    assert operacion_y(0, 5) == -5
