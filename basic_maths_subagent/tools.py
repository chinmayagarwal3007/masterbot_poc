from langchain_core.tools import tool

@tool
def add_no(a: int, b: int) -> int:
    '''
    Docstring for add_no
    
    :param a: first no.
    :type a: int
    :param b: second no.
    :type b: int
    :return: addition of a and b
    :rtype: int
    '''
    return a + b

@tool
def sub_no(a: int, b: int) -> int:
    '''
    Docstring for sub_no
    
    :param a: first no.
    :type a: int
    :param b: second no.
    :type b: int
    :return: subtraction of a and b
    :rtype: int
    '''
    return a - b

@tool
def multiply_no(a: int, b: int) -> int:
    '''
    Docstring for multiply_no
    
    :param a: first no.
    :type a: int
    :param b: second no.
    :type b: int
    :return: multiplication of a and b
    :rtype: int
    '''
    return a * b

@tool
def divide_no(a: int, b: int) -> float:
    '''
    Docstring for divide_no
    
    :param a: first no.
    :type a: int
    :param b: second no.
    :type b: int
    :return: division of a and b
    :rtype: int
    '''
    return a / b
