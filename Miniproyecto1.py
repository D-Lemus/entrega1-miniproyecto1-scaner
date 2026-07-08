import re as regex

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

#conjunto de palabras reservadas
palabras_reservadas = {'if'};



    