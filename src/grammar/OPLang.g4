grammar OPLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text[1:]);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text[1:]);
    elif tk == self.STRINGLIT:
        result = super().emit()
        result.text = result.text[1:-1]
        return result
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text);
    else:
        return super().emit();
}

options{
	language = Python3;
}

// Quy tắc parser cho chương trình
program: classdecl+ EOF;

// Định nghĩa token
CLASS: 'class';
MAIN: 'main';
VOID: 'void';
INT: 'int';
FLOAT: 'float';
STRING: 'string';
BOOLEAN: 'boolean';
BREAK: 'break';
CONTINUE: 'continue';
DO: 'do';
IF: 'if';
ELSE: 'else';
THEN: 'then';
NEW: 'new';
FOR: 'for';
RETURN: 'return';
TRUE: 'true';
FALSE: 'false';
NIL: 'nil';
THIS: 'this';
TO: 'to';
DOWNTO: 'downto';
TILDE: '~';
STATIC: 'static';
FINAL: 'final';
EXTENDS: 'extends';

MINUS: '-';
PLUS: '+';
DIV: '/';
MUL: '*';
INT_DIV: '\\';
MOD: '%';
NEQ: '!=';
EQ: '==';
LT: '<';
GT: '>';
LE: '<=';
GE: '>=';
ASSIGN: ':=';
OR: '||';
AND: '&&';
NOT: '!';
CONCAT: '^';

LSB: '['; // Left Square Bracket
RSB: ']'; // Right Square Bracket
LCB: '{'; // Left Curly Brace
RCB: '}'; // Right Curly Brace
LB: '('; // Left Bracket / Parenthesis
RB: ')'; // Right Bracket / Parenthesis
AMP: '&';

SEMI: ';'; // Semicolon
COLON: ':'; // Colon
DOT: '.'; // Dot
COMMA: ','; // Comma

INTLIT: [0-9]+;
FLOATLIT: DIGIT+ '.' DIGIT* EXP? | DIGIT+ EXP | '.' DIGIT+ EXP?;
STRINGLIT: '"' (ESC_SEQ | ~["\\\r\n])* '"';
BOOLEANLIT: TRUE | FALSE;
ID: [a-zA-Z_][a-zA-Z0-9_]*;

// Quy tắc khai báo lớp
classdecl: CLASS ID (EXTENDS ID)? '{' member* '}';

// Quy tắc thành viên lớp (thuộc tính, phương thức, constructor, destructor)
member:
	attrdecl
	| methoddecl
	| mainmethod
	| constructordecl
	| destructordecl;

// Quy tắc khai báo thuộc tính
attrdecl: (STATIC | FINAL)* type attrlist SEMI;

// Danh sách thuộc tính, có thể gán giá trị ban đầu
attrlist: attritem (',' attritem)*;
attritem: ID ('=' expr)?;

// Quy tắc khai báo phương thức
methoddecl: (STATIC)? type ID '(' paramlist? ')' blockstmt;

// Quy tắc hàm main
mainmethod: STATIC VOID MAIN '(' ')' blockstmt;
// Quy tắc khai báo constructor
constructordecl: ID '(' paramlist? ')' blockstmt;

// Quy tắc khai báo destructor
destructordecl: TILDE ID '(' ')' blockstmt;

// Quy tắc kiểu dữ liệu
type:
	primitiveType
	| arrayType
	| VOID
	| ID; // class type, ví dụ: Test obj;

primitiveType: INT | FLOAT | STRING | BOOLEAN;

arrayType: primitiveType LSB INTLIT RSB;

// Quy tắc tham số phương thức/constructor
paramlist: param (';' param)*;
param: type ID;

// Quy tắc khối lệnh
blockstmt: LCB vardecl* stmt* RCB;

vardecl: type varlist SEMI;

varlist: varitem (COMMA varitem)*;

varitem: ID (ASSIGN expr)?;

// Quy tắc câu lệnh
stmt:
	attrdecl
	| methoddecl
	| constructordecl
	| destructordecl
	| blockstmt
	| ifStatement
	| forStatement
	| BREAK SEMI
	| CONTINUE SEMI
	| RETURN expr? SEMI
	| assignstmt
	| expr SEMI;

assignstmt: lhs ASSIGN expr SEMI;

lhs: ID | expr DOT ID | expr LSB expr RSB | ID;

ifStatement: IF LB expr RB THEN statement (ELSE statement)?;

assignmentStatement: lhs ASSIGN expr SEMI;

blockStatement: LCB (vardecl | statement)* RCB;

forStatement: FOR ID ':=' expr (TO | DOWNTO) expr DO statement;

returnStatement: RETURN expr? SEMI;

// Break / Continue
breakStatement: BREAK SEMI;
continueStatement: CONTINUE SEMI;

// Method call statement (nếu cần)
methodCallStatement: memberAccessExpr SEMI;

// Method Invocation Statement
methodInvocationStatement: memberAccessExpr SEMI;

statement:
	blockStatement
	| assignmentStatement
	| ifStatement
	| forStatement
	| returnStatement
	| breakStatement
	| continueStatement
	| methodCallStatement
	| methodInvocationStatement;

expr: logicalOrExpr;

// --- top-down expression chain ---
logicalOrExpr: logicalAndExpr (OR logicalAndExpr)*;

logicalAndExpr: equalityExpr (AND equalityExpr)*;

equalityExpr: relationalExpr ((EQ | NEQ) relationalExpr)*;

relationalExpr: concatExpr ((LT | LE | GT | GE) concatExpr)*;

concatExpr: additiveExpr (CONCAT additiveExpr)*;

additiveExpr:
	multiplicativeExpr ((PLUS | MINUS) multiplicativeExpr)*;

multiplicativeExpr:
	unaryExpr ((MUL | DIV | INT_DIV | MOD) unaryExpr)*;

unaryExpr: (PLUS | MINUS | NOT) unaryExpr | memberAccessExpr;

// --- member access & primary ---
memberAccessExpr:
	primaryAtom ((LSB expr RSB) | (DOT ID (LB arglist? RB)?))*;

primaryAtom:
	literal
	| THIS
	| ID
	| LB expr RB
	| objectCreation
	| arrayliteral;

arglist: expr (COMMA expr)*;

objectCreation: NEW ID LB arglist? RB;

//Parser rule
literal: INTLIT | FLOATLIT | STRINGLIT | BOOLEANLIT | NIL;

arrayliteral: '{' literal (',' literal)* '}';

//Token skip space
WS: [ \t\r\n\f]+ -> skip; // skip spaces, tabs 

//Line comment skip
LINE_COMMENT: '#' ~[\r\n]* -> skip;

//Block comment skip
BLOCK_COMMENT: '/*' .*? '*/' -> skip;

fragment DIGIT: [0-9];
fragment EXP: [eE] [+-]? DIGIT+;
fragment ESC_SEQ: '\\' [bfnrt"\\];
ERROR_CHAR: .;
ILLEGAL_ESCAPE:
	'"' (~["\\\r\n] | '\\' [bfnrt"\\])* '\\' ~[bfnrt"\\];

UNCLOSE_STRING: '"' (ESC_SEQ | ~["\\\r\n])* EOF;