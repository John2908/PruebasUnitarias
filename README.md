# README.md — Prueba unitaria en Python

## Objetivo

Crear un proyecto simple en Python con dos funciones (`operacion_x` y `operacion_y`) y sus pruebas unitarias usando `pytest`. Subir el resultado a GitHub.

## Pasos realizados

1. **Crear proyecto y entorno virtual:**

   ```bash
   mkdir prueba-unitaria-python
   cd prueba-unitaria-python
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Instalar dependencias:**

   ```bash
   pip install pytest
   ```

3. **Crear funciones en `operaciones.py`:**

   ```python
   def operacion_x(a, b):
       return (a * 2) + (b * 3)

   def operacion_y(a, b):
       return (a ** 2) + (b ** 2)
   ```

4. **Crear pruebas en `test_operaciones.py`:**

   ```python
   from operaciones import operacion_x, operacion_y

   def test_operacion_x_valores_positivos():
       assert operacion_x(2, 3) == 13

   def test_operacion_x_con_negativos():
       assert operacion_x(-1, 1) == 1

   def test_operacion_x_con_ceros():
       assert operacion_x(0, 0) == 0

   def test_operacion_y_valores_positivos():
       assert operacion_y(3, 4) == 25

   def test_operacion_y_con_negativos():
       assert operacion_y(-2, -3) == 13

   def test_operacion_y_con_ceros():
       assert operacion_y(0, 5) == 25
   ```

5. **Ejecutar pruebas:**

   ```bash
   pytest -v
   ```

   **Salida esperada:** 6 pruebas PASSED.

6. **Subir a GitHub:**

   ```bash
   git init
   git add .
   git commit -m "Pruebas unitarias con pytest"
   git branch -M main
   git remote add origin <URL_REPO>
   git push -u origin main
   ```

## Resultado esperado

* Todas las pruebas deben pasar correctamente.
* El repositorio en GitHub debe contener `operaciones.py`, `test_operaciones.py`, `.gitignore` y `README.md` documentado.

---

**Fin del resumen.**
