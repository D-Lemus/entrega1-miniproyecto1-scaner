import re as regex
from tkinter import SE

def es_espacio(c):
    return c == ' '; 

def operador(c):
    return c in '+-*/%<>=!&|^~';

def es_entero(c):
    return c.isdigit();

def es_hexa(c):
    return c in '0123456789abcdefABCDEF';

def es_letra_id(c):
    return c.isalpha() or c in '$_';

def es_letra_o_numero_id(c):
    return c.isalnum() or c in '$_';

def es_delimitador(c):
    return c in '(){}[];,.';

PALABRAS_RESERVADA = set(['if']);

ESTADOS_FINALES = {
    'Q27' : 'DELIMITADOR',
    'Q16' : 'ESPACIO',
    'Q20' : 'SUMA',
    'Q18' : 'INCREMENTO',
    'Q25' : 'ASIGNACION',
    'Q26' : 'IGUAL',
    'Q21' : 'IDENTIFICADOR',
    'Q13' : 'PALABRAS_RESERVADA',
    'Q15' : 'IDENTIFICADOR',      
    'Q9' : 'FLOTANTE',
    'Q5' : 'HEXADECIMAL',
    'Q2' : 'ENTERO',
    'Q10' : 'ENTERO',
}

PALABRAS_RESERVADAS = {'if', 'for', 'while', 'int', 'float', 'true', 'false'}

TABLA_TRANSICIONES = {

    'Q0': [
        (es_espacio, 'Q19', True),
        (lambda c: c == '+', 'Q17', True),
        (lambda c: c == '=', 'Q22', True),
        (lambda c: c == '0', 'Q1', True),
        (lambda c: c.isdigit() and c != '0', 'Q6', True),
        (lambda c: c == 'i', 'Q11', True),
        (lambda c: es_letra_id(c) and c != 'i', 'Q14', True),
        (es_delimitador, 'Q27', True),
    ],

    'Q1': [
        (lambda c: c == 'x', 'Q3', True),
        (lambda c: c == '.', 'Q7', True),
        (lambda c: True, 'Q2', False),
    ],

    'Q3': [
        (es_hexa, 'Q4', True),
    ],

    'Q4': [
        (es_hexa, 'Q4', True),
        (lambda c: True, 'Q5', False),
    ],

    'Q6': [
        (es_entero, 'Q6', True),
        (lambda c: c == '.', 'Q7', True),
        (lambda c: True, 'Q10', False),
    ],

    'Q7': [
        (es_entero, 'Q8', True),
    ],

    'Q8': [
        (es_entero, 'Q8', True),
        (lambda c: True, 'Q9', False),
    ],

    'Q11': [
        (lambda c: c == 'f', 'Q12', True),
        (lambda c: es_letra_o_numero_id(c) and c != 'f', 'Q14', True),
        (lambda c: True, 'Q21', False),
    ],

    'Q12': [
        (es_letra_o_numero_id, 'Q14', True),
        (lambda c: True, 'Q13', False),
    ],

    'Q14': [
        (es_letra_o_numero_id, 'Q14', True),
        (lambda c: True, 'Q15', False),
    ],

    'Q17': [
        (lambda c: c == '+', 'Q18', True),
        (lambda c: True, 'Q20', False),
    ],

    'Q19': [
        (es_espacio, 'Q19', True),
        (lambda c: True, 'Q16', False),
    ],

    'Q22': [
        (lambda c: c == '=', 'Q26', True),
        (lambda c: True, 'Q25', False),
    ],

}


def tokenizacion(cadena):
    #Estado Inicial
    tokens = []
    estado = 'Q0'
    token = ''
    i = 0 

    while i < len(cadena):
        c = cadena[i]

        if c == '\n':
            i+=1
            continue

        if estado in TABLA_TRANSICIONES:
            regla = TABLA_TRANSICIONES[estado]
            regla_usada = False

            for condicion, siguiente, consumir in regla:
                if condicion(c):
                    regla_usada = True
                    if consumir:
                        token += c
                        i+=1
                    estado = siguiente
                    break


        #si no se uso ninguna regla
        #TODO


        #si llega a estados Finales
        #TODO 
                


        i+=1