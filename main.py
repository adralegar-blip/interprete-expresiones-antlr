"""Intérprete de expresiones aritméticas.

Uso:
    python main.py                 # modo interactivo (REPL)
    python main.py programa.txt    # ejecuta un fichero
"""
import sys

from expr import Evaluator
from expr.evaluator import ExprSyntaxError


def repl():
    ev = Evaluator()
    print("Intérprete de expresiones. Ctrl+D (Ctrl+Z en Windows) para salir.")
    while True:
        try:
            line = input(">>> ")
        except EOFError:
            print()
            return
        try:
            ev.run(line)
        except (ExprSyntaxError, NameError, ZeroDivisionError) as e:
            print(f"Error: {e}")


def main(argv):
    if len(argv) > 1:
        with open(argv[1], encoding="utf-8") as f:
            Evaluator().run(f.read())
    else:
        repl()


if __name__ == "__main__":
    main(sys.argv)
