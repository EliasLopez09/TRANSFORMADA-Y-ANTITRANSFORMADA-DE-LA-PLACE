from flask import Flask, render_template, request
import sympy as sp
from sympy.integrals.transforms import laplace_transform, inverse_laplace_transform
from sympy import Function

app = Flask(__name__)

# Symbolic variables
t, s = sp.symbols('t s')

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/laplace', methods=['POST'])
def laplace():
    expr = request.form.get('expression')
    try:
        f = sp.sympify(expr)
        result = laplace_transform(f, t, s, noconds=True)
        output = f"F(s) = {sp.simplify(result)}"
    except Exception as e:
        output = f"Error: {e}"
    return render_template('result.html', title="Transformada de Laplace", input=expr, output=output)

@app.route('/antilaplace', methods=['POST'])
def antilaplace():
    expr = request.form.get('expression')
    try:
        f = sp.sympify(expr)
        result = inverse_laplace_transform(f, s, t)
        output = f"F(t) = {sp.simplify(result)}"
    except Exception as e:
        output = f"Error: {e}"
    return render_template('result.html', title="Antitransformada de Laplace", input=expr, output=output)

@app.route('/solve', methods=['POST'])
def solve_ode():
    ecuacion = request.form.get('expression')
    try:
        F = Function('F')
        eq = sp.sympify(ecuacion)
        sol = sp.dsolve(eq, F(t))
        output = str(sol)
    except Exception as e:
        output = f"Error: {e}"
    return render_template('result.html', title="Solución de EDO", input=ecuacion, output=output)

if __name__ == '__main__':
    app.run(debug=True)