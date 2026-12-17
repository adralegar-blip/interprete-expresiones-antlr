"""Evaluador del lenguaje de expresiones mediante el patrón Visitor de ANTLR4."""
from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from .generated.ExprLexer import ExprLexer
from .generated.ExprParser import ExprParser
from .generated.ExprVisitor import ExprVisitor


class ExprSyntaxError(Exception):
    pass


class _RaiseOnError(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise ExprSyntaxError(f"línea {line}:{column} {msg}")


class Evaluator(ExprVisitor):
    """Recorre el árbol sintáctico y calcula cada sentencia.

    Las variables se guardan en ``self.memory`` y se conservan entre llamadas,
    lo que permite usarlo como REPL.
    """

    def __init__(self, out=print):
        self.memory = {}
        self.out = out

    # --- sentencias ---
    def visitProg(self, ctx):
        result = None
        for st in ctx.stat():
            value = self.visit(st)
            if value is not None:
                result = value
        return result

    def visitAssign(self, ctx):
        value = self.visit(ctx.expr())
        self.memory[ctx.ID().getText()] = value
        return None

    def visitPrintStmt(self, ctx):
        value = self.visit(ctx.expr())
        self.out(value)
        return value

    visitPrintExpr = visitPrintStmt

    def visitBlank(self, ctx):
        return None

    # --- expresiones ---
    def visitInt(self, ctx):
        return int(ctx.INT().getText())

    def visitFloat(self, ctx):
        return float(ctx.FLOAT().getText())

    def visitId(self, ctx):
        name = ctx.ID().getText()
        if name not in self.memory:
            raise NameError(f"Variable '{name}' no definida")
        return self.memory[name]

    def visitParens(self, ctx):
        return self.visit(ctx.expr())

    def visitUnary(self, ctx):
        value = self.visit(ctx.expr())
        return -value if ctx.op.text == "-" else value

    def visitPower(self, ctx):
        return self.visit(ctx.expr(0)) ** self.visit(ctx.expr(1))

    def visitMulDiv(self, ctx):
        left, right = self.visit(ctx.expr(0)), self.visit(ctx.expr(1))
        if ctx.op.text == "*":
            return left * right
        if right == 0:
            raise ZeroDivisionError("División por cero")
        return left / right

    def visitAddSub(self, ctx):
        left, right = self.visit(ctx.expr(0)), self.visit(ctx.expr(1))
        return left + right if ctx.op.text == "+" else left - right

    # --- punto de entrada ---
    def run(self, source: str):
        if not source.endswith("\n"):
            source += "\n"
        lexer = ExprLexer(InputStream(source))
        parser = ExprParser(CommonTokenStream(lexer))
        for rec in (lexer, parser):
            rec.removeErrorListeners()
            rec.addErrorListener(_RaiseOnError())
        return self.visit(parser.prog())


def evaluate(source: str, out=print):
    """Evalúa un programa completo y devuelve el último valor mostrado."""
    return Evaluator(out=out).run(source)
