

def sumar(a:float,b:float) -> float:
    return a + b

def restar(a:float,b:float) -> float:
    return a - b

def multiplicar(a:float,b:float) -> float:
    return a * b

def dividir(a:float,b:float) -> float:

    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b

def modulo_experimental(a:float,b:float) -> float:
    return a % b

if __name__ == "__main__":
    print("Resultado suma 5 + 3 =", sumar(5, 3))
    print("Resta 5 - 3 =", restar(5, 3))
    print("Multiplicacion 5 * 3 = ",multiplicar(5,3))
        