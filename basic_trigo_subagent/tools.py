from langchain_core.tools import tool
import math

@tool
def sin_no(a: int) -> float:
    '''
    Docstring for sin_no
    
    :param a: input no.
    :type a: int
    :return: sin of a
    :rtype: float
    '''
    return math.sin(a)

@tool
def cos_no(a: int) -> float:
    '''
    Docstring for cos_no
    
    :param a: input no.
    :type a: int
    :return: cos of a
    :rtype: float
    '''
    return math.cos(a)

@tool
def tan_no(a: int) -> float:
    '''
    Docstring for tan_no
    
    :param a: input no.
    :type a: int
    :return: tan of a
    :rtype: float
    '''
    return math.tan(a)
