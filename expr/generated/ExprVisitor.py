# Generated from Expr.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ExprParser import ExprParser
else:
    from ExprParser import ExprParser

# This class defines a complete generic visitor for a parse tree produced by ExprParser.

class ExprVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ExprParser#prog.
    def visitProg(self, ctx:ExprParser.ProgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Assign.
    def visitAssign(self, ctx:ExprParser.AssignContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#PrintStmt.
    def visitPrintStmt(self, ctx:ExprParser.PrintStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#PrintExpr.
    def visitPrintExpr(self, ctx:ExprParser.PrintExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Blank.
    def visitBlank(self, ctx:ExprParser.BlankContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Float.
    def visitFloat(self, ctx:ExprParser.FloatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#MulDiv.
    def visitMulDiv(self, ctx:ExprParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#AddSub.
    def visitAddSub(self, ctx:ExprParser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Parens.
    def visitParens(self, ctx:ExprParser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Id.
    def visitId(self, ctx:ExprParser.IdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Unary.
    def visitUnary(self, ctx:ExprParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Int.
    def visitInt(self, ctx:ExprParser.IntContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ExprParser#Power.
    def visitPower(self, ctx:ExprParser.PowerContext):
        return self.visitChildren(ctx)



del ExprParser