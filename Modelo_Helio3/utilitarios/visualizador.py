"""
Módulo de Visualização para o Projeto Helio-3.
Gera gráficos científicos de alta qualidade.
Autor: Luiz Tiago Wilcke
"""
import matplotlib.pyplot as plt
import numpy as np
import os
from modelos.atomico import ModeloAtomicoHelio3
from modelos.fusao import ModeloFusaoHelio3

class VisualizadorHelio3:
    def __init__(self, diretorio_saida="resultados"):
        self.diretorio_saida = diretorio_saida
        if not os.path.exists(diretorio_saida):
            os.makedirs(diretorio_saida)
            
        plt.style.use('seaborn-v0_8-muted')
        plt.rcParams.update({
            "font.family": "serif",
            "font.size": 12,
            "axes.labelsize": 14,
            "axes.titlesize": 16,
            "axes.grid": True,
            "grid.alpha": 0.3
        })

    def plotar_densidade_atomica(self):
        """Plota a densidade de probabilidade radial dos elétrons do Hélio-3."""
        modelo = ModeloAtomicoHelio3()
        modelo.resolver_estado_fundamental()
        
        r = np.linspace(0, 5, 500)
        rho = modelo.obter_densidade_eletronica(r)
        
        plt.figure()
        plt.plot(r, rho, 'b-', linewidth=2, label=r'Densidade Radial $\rho(r)$')
        plt.fill_between(r, rho, color='blue', alpha=0.1)
        plt.xlabel('Raio $r$ ($a_0$)')
        plt.ylabel('Densidade de Probabilidade $P(r)$')
        plt.title('Densidade de Probabilidade do Estado Fundamental - He-3')
        plt.legend()
        plt.savefig(os.path.join(self.diretorio_saida, "densidade_atomica.png"), dpi=300)
        plt.close()

    def plotar_secoes_de_choque(self):
        # Plota as seções de choque de fusão D-He3.
        modelo = ModeloFusaoHelio3()
        energias = np.linspace(10, 500, 100)
        sigmas = [modelo.secao_de_choque(e * 1000, 'D-He3') for e in energias]
        
        plt.figure()
        plt.semilogy(energias, sigmas, 'r-', linewidth=2, label=r'D + $^3$He $\to$ $^4$He + p')
        plt.xlabel('Energia de Centro de Massa $E$ (keV)')
        plt.ylabel('Seção de Choque $\sigma(E)$ (barns)')
        plt.title('Seção de Choque Nuclear para D-He3')
        plt.legend()
        plt.savefig(os.path.join(self.diretorio_saida, "secao_choque_fusao.png"), dpi=300)
        plt.close()

    def plotar_reatividade(self):
        """Plota a reatividade <sigma v> em função da temperatura."""
        modelo = ModeloFusaoHelio3()
        temps = np.logspace(0, 3, 100)
        taxas_dhe3 = [modelo.reatividade_bosch_hale(t, 'D-He3') for t in temps]
        taxas_he3he3 = [modelo.reatividade_bosch_hale(t, 'He3-He3') for t in temps]
        
        plt.figure()
        plt.loglog(temps, taxas_dhe3, 'g-', linewidth=2, label=r'D + $^3$He')
        plt.loglog(temps, taxas_he3he3, 'm--', linewidth=2, label=r'$^3$He + $^3$He')
        plt.xlabel('Temperatura do Íon $T$ (keV)')
        plt.ylabel(r'Reatividade $\langle \sigma v \rangle$ ($m^3/s$)')
        plt.title('Reatividade de Fusão vs. Temperatura do Plasma')
        plt.legend()
        plt.savefig(os.path.join(self.diretorio_saida, "reatividade.png"), dpi=300)
        plt.close()
