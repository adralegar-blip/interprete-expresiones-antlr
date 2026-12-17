grammar Expr;

prog: stat* EOF ;

stat
    : ID '=' expr NEWLINE       # Assign
    | 'print' expr NEWLINE      # PrintStmt
    | expr NEWLINE              # PrintExpr
    | NEWLINE                   # Blank
    ;

// Precedencia de mayor a menor: ^ (asociativo por la derecha), signo, * /, + -
expr
    : <assoc=right> expr '^' expr   # Power
    | op=('+'|'-') expr             # Unary
    | expr op=('*'|'/') expr        # MulDiv
    | expr op=('+'|'-') expr        # AddSub
    | FLOAT                         # Float
    | INT                           # Int
    | ID                            # Id
    | '(' expr ')'                  # Parens
    ;

ID      : [a-zA-Z_][a-zA-Z_0-9]* ;
FLOAT   : [0-9]+ '.' [0-9]+ ;
INT     : [0-9]+ ;
NEWLINE : '\r'? '\n' ;
COMMENT : '#' ~[\r\n]* -> skip ;
WS      : [ \t]+ -> skip ;
