"""
Métodos Numéricos para o Projeto Helio-3.
Inclui integração, solucionadores de EDO e otimização.
Autor: Luiz Tiago Wilcke
"""
import numpy as np
from scipy.optimize import minimize

def regra_simpson(f, a, b, n):
    """Integração numérica usando a regra de Simpson 1/3."""
    if n % 2: n += 1
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return h/3 * (y[0] + y[-1] + 4*np.sum(y[1:-1:2]) + 2*np.sum(y[2:-2:2]))

def runge_kutta_4(df, y0, t):
    """
    Solucionador de EDO Runge-Kutta de 4ª ordem.
    df: função(y, t) que retorna dy/dt
    y0: estado inicial
    t: array de tempo
    """
    n = len(t)
    y = np.zeros((n, len(y0)))
    y[0] = y0
    for i in range(n - 1):
        h = t[i+1] - t[i]
        k1 = df(y[i], t[i])
        k2 = df(y[i] + k1*h/2, t[i] + h/2)
        k3 = df(y[i] + k2*h/2, t[i] + h/2)
        k4 = df(y[i] + k3*h, t[i] + h)
        y[i+1] = y[i] + (h/6)*(k1 + 2*k2 + 2*k3 + k4)
    return y

def solucionador_variacional(funcional_energia, estimativa_inicial, limites=None):
    """
    Encontra o parâmetro que minimiza a energia usando o princípio variacional.
    """
    resultado = minimize(funcional_energia, estimativa_inicial, bounds=limites, method='L-BFGS-B')
    return resultado.x, resultado.fun

def integracao_monte_carlo(f, limites, n_amostras=100000):
    """
    Integração de Monte Carlo N-dimensional.
    limites: lista de (min, max) para cada dimensão.
    """
    dimensoes = len(limites)
    amostras = np.random.uniform(0, 1, (n_amostras, dimensoes))
    volume = 1.0
    for i, (b_min, b_max) in enumerate(limites):
        amostras[:, i] = b_min + amostras[:, i] * (b_max - b_min)
        volume *= (b_max - b_min)
        
    valores_f = f(amostras)
    return volume * np.mean(valores_f)
