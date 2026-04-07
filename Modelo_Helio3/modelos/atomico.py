"""
Modelo da Estrutura Atômica do Hélio-3.
Utiliza o princípio variacional para estimar a energia do estado fundamental.
Autor: Luiz Tiago Wilcke
"""
import numpy as np
from nucleo.fisica import Z_HELIO, HARTREE_PARA_EV
from nucleo.numerico import solucionador_variacional

class ModeloAtomicoHelio3:
    def __init__(self):
        self.z = Z_HELIO
        self.parametros = None
        self.energia = None

    def funcional_energia_estado_fundamental(self, params):
        """
        Funcional de energia para o átomo de hélio usando função tentativa exponencial:
        psi(r1, r2) = exp(-zeta * r1) * exp(-zeta * r2)
        params[0] é zeta (a carga efetiva).
        """
        zeta = params[0]
        # Em unidades atômicas:
        # E = zeta^2 - 2*Z*zeta + 5/8 * zeta
        energia = zeta**2 - 2 * self.z * zeta + (5/8) * zeta
        return energia

    def resolver_estado_fundamental(self):
        """Resolve para o zeta ótimo e a energia mínima."""
        estimativa_inicial = [self.z]
        limites = [(0.1, 4.0)]
        self.parametros, self.energia = solucionador_variacional(self.funcional_energia_estado_fundamental, estimativa_inicial, limites)
        return self.parametros[0], self.energia

    def obter_densidade_eletronica(self, r):
        """
        Calcula a densidade de probabilidade radial normalizada: rho(r).
        rho(r) = 4 * zeta^3 * r^2 * exp(-2 * zeta * r)
        """
        if self.parametros is None:
            self.resolver_estado_fundamental()
            
        zeta = self.parametros[0]
        return 4 * (zeta**3) * (r**2) * np.exp(-2 * zeta * r)

    def obter_energia_ionizacao(self):
        """Estima a primeira energia de ionização: E(He+) - E(He)."""
        if self.energia is None:
            self.resolver_estado_fundamental()
            
        # Energia do He+ (tipo Hidrogênio): -Z^2 / 2 = -2 u.a.
        e_he_mais = - (self.z**2) / 2.0
        return e_he_mais - self.energia

if __name__ == "__main__":
    modelo = ModeloAtomicoHelio3()
    zeta, energia = modelo.resolver_estado_fundamental()
    print(f"Carga efetiva ótima (zeta): {zeta:.4f}")
    print(f"Energia do estado fundamental: {energia:.4f} Hartree ({energia * HARTREE_PARA_EV:.4f} eV)")
    print(f"Energia de ionização: {modelo.obter_energia_ionizacao() * HARTREE_PARA_EV:.4f} eV")
