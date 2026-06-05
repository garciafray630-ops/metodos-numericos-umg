from xml.dom.minidom import Element

from flask import Flask, render_template, request, send_file
from metodos import (
    biseccion,
    secante,
    newton,
    muller
)

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import math
import os

from flask import send_file

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

from datetime import datetime
app = Flask(__name__)
# ==========================
# VARIABLES PDF
# ==========================
ultima_funcion = ""
ultimo_metodo = ""
ultimo_resultado = ""
ultima_tabla = []
ultimas_columnas = []

# ==========================
# GRAFICAR FUNCION
# ==========================
def generar_grafica(funcion):

    try:

        x = np.linspace(-10, 10, 1000)

        y = []

        for valor in x:

            try:

                resultado = eval(
                    funcion,
                    {
                        "__builtins__": {},
                        "x": valor,
                        "math": math,
                        "np": np,
                        "sin": math.sin,
                        "cos": math.cos,
                        "tan": math.tan,
                        "sqrt": math.sqrt,
                        "log": math.log,
                        "exp": math.exp
                    }
                )

                y.append(resultado)

            except:
                y.append(np.nan)

        plt.figure(figsize=(8,4))

        plt.plot(x, y)

        plt.axhline(0)

        plt.axvline(0)

        plt.grid(True)

        plt.title(f"f(x) = {funcion}")

        ruta = os.path.join(
            "static",
            "grafica.png"
        )

        plt.savefig(ruta)

        plt.close()

        return "grafica.png"

    except:

        return None


# ==========================
# PAGINA PRINCIPAL
# ==========================

@app.route("/", methods=["GET", "POST"])
def inicio():

    global ultima_funcion
    global ultimo_metodo
    global ultimo_resultado
    global ultima_tabla
    global ultimas_columnas

    resultado = None
    tabla = []
    columnas = []
    grafica = None

    if request.method == "POST":

        try:

            funcion = request.form["funcion"]
            metodo = request.form["metodo"]

            ultima_funcion = funcion
            ultimo_metodo = metodo

            tolerancia = float(
                request.form["tolerancia"]
            )

            grafica = generar_grafica(funcion)

            if metodo == "Bisección":

                columnas = [
                    "Iteración",
                    "a",
                    "b",
                    "xr",
                    "Error"
                ]

                tabla = biseccion(
                    funcion,
                    float(request.form["x0"]),
                    float(request.form["x1"]),
                    tolerancia
                )

                resultado = tabla[-1][3]

            elif metodo == "Secante":

                columnas = [
                    "Iteración",
                    "x0",
                    "x1",
                    "xn",
                    "Error"
                ]

                tabla = secante(
                    funcion,
                    float(request.form["x0"]),
                    float(request.form["x1"]),
                    tolerancia
                )

                resultado = tabla[-1][3]

            elif metodo == "Newton-Raphson":

                columnas = [
                    "Iteración",
                    "xn",
                    "xn+1",
                    "Error"
                ]

                tabla = newton(
                    funcion,
                    float(request.form["x0"]),
                    tolerancia
                )

                resultado = tabla[-1][2]

            elif metodo == "Muller":

                columnas = [
                    "Iteración",
                    "x0",
                    "x1",
                    "x2",
                    "x3",
                    "Error"
                ]

                tabla = muller(
                    funcion,
                    float(request.form["x0"]),
                    float(request.form["x1"]),
                    float(request.form["x2"]),
                    tolerancia
                )

                resultado = tabla[-1][4]

            ultimo_resultado = resultado
            ultima_tabla = tabla
            ultimas_columnas = columnas

        except Exception as e:

            resultado = f"Error: {str(e)}"

    return render_template(
    "index.html",
    resultado=resultado,
    tabla=tabla,
    columnas=columnas,
    grafica=grafica,
    funcion=ultima_funcion,
    metodo=ultimo_metodo
)
# ==========================
# EXPORTAR PDF
# ==========================
# ==========================
# EXPORTAR PDF
# ==========================
@app.route("/pdf")
def exportar_pdf():

    archivo = "Reporte_Metodos_Numericos.pdf"

    doc = SimpleDocTemplate(
        archivo,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    estilos = getSampleStyleSheet()

    elementos = []

    # ==========================
    # LOGO UMG
    # ==========================
    try:

        logo = Image(
            "static/umg.png",
            width=90,
            height=90
        )

        logo.hAlign = "CENTER"

        elementos.append(logo)

    except:
        pass

    elementos.append(
        Spacer(1,10)
    )

    # ==========================
    # TITULO
    # ==========================
    elementos.append(
        Paragraph(
            "<b>REPORTE AUTOMÁTICO DE MÉTODOS NUMÉRICOS</b>",
            estilos["Title"]
        )
    )

    elementos.append(
        Paragraph(
            "<b>UNIVERSIDAD MARIANO GÁLVEZ DE GUATEMALA</b>",
            estilos["Heading2"]
        )
    )

    elementos.append(
        Paragraph(
            "Facultad de Ingeniería en Sistemas, Informática y Ciencias de la Computación",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Paragraph(
            "Proyecto Final - Métodos Numéricos",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,20)
    )

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    elementos.append(
        Paragraph(
            f"<b>Fecha de generación:</b> {fecha}",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Paragraph(
            "__________________________________________________________",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,10)
    )

    # ==========================
    # DATOS DEL CALCULO
    # ==========================
    elementos.append(
        Paragraph(
            "DATOS DEL CÁLCULO",
            estilos["Heading2"]
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Método:</b> {ultimo_metodo}",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Función:</b> {ultima_funcion}",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Resultado Aproximado:</b> {ultimo_resultado}",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,15)
    )

    # ==========================
    # DESCRIPCION DEL METODO
    # ==========================
    descripcion = ""
    formula = ""

    if ultimo_metodo == "Bisección":

        descripcion = (
            "El método de Bisección localiza una raíz "
            "dividiendo repetidamente un intervalo donde "
            "existe cambio de signo."
        )

        formula = "xr = (a + b) / 2"

    elif ultimo_metodo == "Secante":

        descripcion = (
            "El método de la Secante aproxima la raíz "
            "mediante una recta secante entre dos puntos."
        )

        formula = (
            "xn = x1 - f(x1)(x1 - x0) / (f(x1) - f(x0))"
        )

    elif ultimo_metodo == "Newton-Raphson":

        descripcion = (
            "El método Newton-Raphson utiliza la derivada "
            "de la función para aproximar la raíz."
        )

        formula = (
            "xn+1 = xn - f(xn) / f'(xn)"
        )

    elif ultimo_metodo == "Muller":

        descripcion = (
            "El método de Muller emplea interpolación "
            "cuadrática para aproximar raíces."
        )

        formula = (
            "Interpolación cuadrática"
        )

    elementos.append(
        Paragraph(
            "DESCRIPCIÓN DEL MÉTODO",
            estilos["Heading2"]
        )
    )

    elementos.append(
        Paragraph(
            descripcion,
            estilos["BodyText"]
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Fórmula utilizada:</b> {formula}",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,15)
    )

    # ==========================
    # INTERPRETACION
    # ==========================
    elementos.append(
        Paragraph(
            "INTERPRETACIÓN DEL RESULTADO",
            estilos["Heading2"]
        )
    )

    elementos.append(
        Paragraph(
            f"""
            La raíz aproximada encontrada para la función
            <b>{ultima_funcion}</b> fue
            <b>{ultimo_resultado}</b>,
            utilizando el método numérico
            <b>{ultimo_metodo}</b>.
            """,
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,15)
    )

    # ==========================
    # TABLA
    # ==========================
    if ultimas_columnas:

        datos = [ultimas_columnas]

        for fila in ultima_tabla:
            datos.append(list(fila))

        tabla_pdf = Table(datos)

        tabla_pdf.setStyle(
            TableStyle([

                ('BACKGROUND',
                 (0,0),
                 (-1,0),
                 colors.HexColor('#003366')),

                ('TEXTCOLOR',
                 (0,0),
                 (-1,0),
                 colors.white),

                ('FONTNAME',
                 (0,0),
                 (-1,0),
                 'Helvetica-Bold'),

                ('GRID',
                 (0,0),
                 (-1,-1),
                 1,
                 colors.black),

                ('ALIGN',
                 (0,0),
                 (-1,-1),
                 'CENTER'),

                ('ROWBACKGROUNDS',
                 (0,1),
                 (-1,-1),
                 [colors.whitesmoke,
                  colors.lightgrey])

            ])
        )

        elementos.append(
            Paragraph(
                "TABLA DE ITERACIONES",
                estilos["Heading2"]
            )
        )

        elementos.append(tabla_pdf)

    elementos.append(
        Spacer(1,20)
    )

    # ==========================
    # GRAFICA
    # ==========================
    try:

        elementos.append(
            Paragraph(
                "GRÁFICA DE LA FUNCIÓN",
                estilos["Heading2"]
            )
        )

        grafica = Image(
            "static/grafica.png",
            width=420,
            height=250
        )

        grafica.hAlign = "CENTER"

        elementos.append(grafica)

    except:
        pass

    elementos.append(
        Spacer(1,20)
    )

    # ==========================
    # CONCLUSION
    # ==========================
    elementos.append(
        Paragraph(
            "CONCLUSIÓN",
            estilos["Heading2"]
        )
    )

    elementos.append(
        Paragraph(
            f"""
            Mediante el método {ultimo_metodo}
            se obtuvo una aproximación de la raíz
            de la función {ultima_funcion}. Los
            resultados cumplen con la tolerancia
            establecida por el usuario y se reflejan
            en la tabla de iteraciones y en la gráfica
            generada automáticamente por el sistema.
            """,
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,20)
    )

    # ==========================
    # INTEGRANTES
    # ==========================
    elementos.append(
        Paragraph(
            "INTEGRANTES",
            estilos["Heading2"]
        )
    )

    elementos.append(
        Paragraph(
            """
            Marvin Daniel Garcia Rojas<br/>
            Fray Alberto Nicolas Tun Garcia<br/>
            Alvaro Gustavo Mazate Rodriguez
            """,
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,10)
    )

    elementos.append(
        Paragraph(
            "Docente: Ing. Salvador Alejandro Tuna Aguilar",
            estilos["BodyText"]
        )
    )

    elementos.append(
        Spacer(1,20)
    )

    # ==========================
    # PIE
    # ==========================
    elementos.append(
        Paragraph(
            """
            <b>Versión del Sistema:</b> 1.0<br/>
            <b>Tipo:</b> Aplicación Web Flask<br/>
            <b>Universidad Mariano Gálvez de Guatemala</b><br/>
            <b>Generado automáticamente por el sistema.</b>
            """,
            estilos["BodyText"]
        )
    )

    doc.build(elementos)

    return send_file(
        archivo,
        as_attachment=True
    )
# ==========================
# MANUAL DE USUARIO
# ==========================
@app.route("/manual")
def manual():

    return send_file(
        "static/Manual_Usuario.pdf",
        as_attachment=False
    )
# ==========================
# INICIAR APP
# ==========================
if __name__ == "__main__":
    app.run(debug=True)