import re as regex
from tkinter import SE

def es_espacio():
    return c == ' '; 

def operador():
    return c in '+-*/%<>=!&|^~';

def es_entero():
    return c.isdigit();

def es_hexa(); 
    return c in '0123456789abcdefABCDEF';

def es_letra_id():
    return c.isalpha() or c == '$_';

def es_letra_o_numero_id():
    return c.isalnum() or c == '$_';

def es_delimitador():
    return c in '(){}[];,.';

PALABRAS_RESERVADA = set{'if'};

ESTADOS_FINALES = {
    Q27 : 'DELIMITADOR',
    Q16 : 'ESPACIO',
    Q20 : 'SUMA',
    Q18 : 'INCREMENTO',
    Q25 : 'ASIGNACION',
    Q26 : 'IGUAL',
    Q21 : 'IDENTIFICADOR',
    Q15 : 'PALABRAS_RESERVADA',    
    Q9 : 'FLOTANTE',
    Q5 : 'HEXADECIMAL',
    Q2 : 'ENTERO',
}

PALABRAS_RESERVADAS = {'if', 'for', 'while', 'int', 'float', 'true', 'false'}

TABLA_TRANSICIONES = {

    Q0: [
        (es_espacio, Q19, True),
        (lambda c: c == '+', Q17, True),
        (lambda c: c == '=', Q22, True),
        (lambda c: c == '0', Q1, True),
        (lambda c: c.isdigit() and c != '0', Q6, True),
        (lambda c: c == 'i', Q11, True),
        (lambda c: es_letra_id(c) and c != 'i', Q14, True),
        (es_delimitador, Q27, True),
    ],

    Q1: [
        (lambda c: c == 'x', Q3, True),
        (lambda c: c == '.', Q7, True),
        (lambda c: True, Q2, False),
    ],

    Q3: [
        (es_hexa, Q4, True),
    ],

    Q4: [
        (es_hexa, Q4, True),
        (lambda c: True, Q5, False),
    ],

    Q6: [
        (es_entero, Q6, True),
        (lambda c: c == '.', Q7, True),
        (lambda c: True, Q10, False),
    ],

    Q7: [
        (es_entero, Q8, True),
    ],

    Q8: [
        (es_entero, Q8, True),
        (lambda c: True, Q9, False),
    ],

    Q11: [
        (lambda c: c == 'f', Q12, True),
        (lambda c: es_letra_o_numero_id(c) and c != 'f', Q14, True),
        (lambda c: True, Q21, False),
    ],

    Q12: [
        (es_letra_o_numero_id, Q14, True),
        (lambda c: True, Q13, False),
    ],

    Q14: [
        (es_letra_o_numero_id, Q14, True),
        (lambda c: True, Q15, False),
    ],

    Q17: [
        (lambda c: c == '+', Q18, True),
        (lambda c: True, Q20, False),
    ],

    Q19: [
        (es_espacio, Q19, True),
        (lambda c: True, Q16, False),
    ],

    Q22: [
        (lambda c: c == '=', Q26, True),
        (lambda c: True, Q25, False),
    ],

}