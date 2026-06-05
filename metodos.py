import math

# ==========================
# EVALUAR FUNCION
# ==========================
def f(funcion, x):

    return eval(
        funcion,
        {
            "__builtins__": {},
            "x": x,
            "math": math,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "sqrt": math.sqrt,
            "log": math.log,
            "exp": math.exp
        }
    )

# ==========================
# BISECCION
# ==========================
def biseccion(funcion, a, b, tol, max_iter=100):

    datos = []

    if f(funcion,a) * f(funcion,b) > 0:
        raise Exception(
            "No existe cambio de signo en el intervalo."
        )

    xr_anterior = 0

    for i in range(1,max_iter+1):

        xr = (a+b)/2

        if i == 1:
            error = 0
        else:
            error = abs((xr-xr_anterior)/xr)*100

        datos.append([
            i,
            round(a,6),
            round(b,6),
            round(xr,6),
            round(error,6)
        ])

        if error < tol and i > 1:
            break

        if f(funcion,a)*f(funcion,xr) < 0:
            b = xr
        else:
            a = xr

        xr_anterior = xr

    return datos

# ==========================
# SECANTE
# ==========================
def secante(funcion, x0, x1, tol, max_iter=100):

    datos = []

    for i in range(1,max_iter+1):

        fx0 = f(funcion,x0)
        fx1 = f(funcion,x1)

        if (fx1-fx0) == 0:
            raise Exception(
                "División entre cero."
            )

        xn = x1 - (
            fx1*(x1-x0)
        )/(fx1-fx0)

        error = abs(xn-x1)

        datos.append([
            i,
            round(x0,6),
            round(x1,6),
            round(xn,6),
            round(error,6)
        ])

        if error < tol:
            break

        x0 = x1
        x1 = xn

    return datos

# ==========================
# DERIVADA NUMERICA
# ==========================
def derivada(funcion,x):

    h = 0.000001

    return (
        f(funcion,x+h)
        -
        f(funcion,x-h)
    )/(2*h)

# ==========================
# NEWTON RAPHSON
# ==========================
def newton(funcion,x0,tol,max_iter=100):

    datos = []

    for i in range(1,max_iter+1):

        fx = f(funcion,x0)

        dfx = derivada(funcion,x0)

        if dfx == 0:
            raise Exception(
                "Derivada igual a cero."
            )

        xn = x0 - fx/dfx

        error = abs(xn-x0)

        datos.append([
            i,
            round(x0,6),
            round(xn,6),
            round(error,6)
        ])

        if error < tol:
            break

        x0 = xn

    return datos

# ==========================
# MULLER
# ==========================
def muller(
        funcion,
        x0,
        x1,
        x2,
        tol,
        max_iter=100
):

    datos = []

    for i in range(1,max_iter+1):

        h0 = x1 - x0
        h1 = x2 - x1

        d0 = (f(funcion,x1)-f(funcion,x0))/h0
        d1 = (f(funcion,x2)-f(funcion,x1))/h1

        a = (d1-d0)/(h1+h0)

        b = a*h1 + d1

        c = f(funcion,x2)

        discriminante = b**2 - 4*a*c

        if discriminante < 0:
            raise Exception(
                "Raíz compleja encontrada."
            )

        D = math.sqrt(discriminante)

        if abs(b+D) > abs(b-D):
            E = b + D
        else:
            E = b - D

        if E == 0:
            raise Exception(
                "División entre cero."
            )

        h = -2*c/E

        x3 = x2 + h

        error = abs(h)

        datos.append([
            i,
            round(x0,6),
            round(x1,6),
            round(x2,6),
            round(x3,6),
            round(error,6)
        ])

        if error < tol:
            break

        x0 = x1
        x1 = x2
        x2 = x3

    return datos