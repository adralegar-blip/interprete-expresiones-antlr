# Intérprete de expresiones con ANTLR4

Intérprete de un pequeño lenguaje de expresiones aritméticas construido con **ANTLR4** y el patrón **Visitor** en Python. Nació como práctica de *Teoría de la Computación* (Grado en Matemáticas y Computación) y está reescrito y ampliado: errores sintácticos controlados, menos unario, potencia asociativa por la derecha, comentarios, modo REPL y tests.

## Lenguaje

```text
# comentario
a = 5            # asignación
a + 2 * 3        # una expresión suelta se imprime
print a ^ 2      # sentencia print explícita
print -(a - 8) / 2
```

| Precedencia | Operador | Asociatividad |
|---|---|---|
| 1 (mayor) | `^` | derecha (`2^3^2 = 512`) |
| 2 | `+x`, `-x` | — |
| 3 | `*`, `/` | izquierda |
| 4 | `+`, `-` | izquierda |

Tipos: enteros y reales (`3`, `3.5`). Las variables no definidas y la división por cero producen errores con mensaje claro.

## Uso

```bash
pip install -r requirements.txt
python main.py                          # REPL
python main.py examples/programa.txt    # ejecutar un fichero
python -m pytest                        # tests
```

## Estructura

```text
grammar/Expr.g4        gramática ANTLR4
expr/evaluator.py      Visitor que evalúa el árbol sintáctico
expr/generated/        lexer, parser y visitor generados por ANTLR
main.py                CLI / REPL
tests/                 tests con pytest
```

Para regenerar el parser tras cambiar la gramática (requiere Java):

```bash
cd grammar
java -jar antlr-4.13.2-complete.jar -Dlanguage=Python3 -visitor -no-listener -o ../expr/generated Expr.g4
```

## Licencia

MIT
