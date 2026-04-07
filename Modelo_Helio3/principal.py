"""
Arquivo Principal para Execução do Projeto de Modelagem do Hélio-3.
Este script integra os modelos atômico e de fusão, gera resultados e visualizações.
Autor: Luiz Tiago Wilcke
"""
import sys
import os

# Garantir que o diretório atual está no path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modelos.atomico import ModeloAtomicoHelio3
from modelos.fusao import ModeloFusaoHelio3
from utilitarios.visualizador import VisualizadorHelio3
from nucleo.fisica import HARTREE_PARA_EV

def executar_simulacao():
    print("="*60)
    print("PROJETO DE MODELAGEM AVANÇADA DO HÉLIO-3")
    print("Autor: Luiz Tiago Wilcke")
    print("="*60)
    
    # 1. Modelagem Atômica
    print("\n[1] Iniciando Modelagem da Estrutura Atômica...")
    modelo_at = ModeloAtomicoHelio3()
    zeta, energia = modelo_at.resolver_estado_fundamental()
    e_ion = modelo_at.obter_energia_ionizacao()
    
    print(f"    - Carga efetiva calculada (zeta): {zeta:.4f}")
    print(f"    - Energia do estado fundamental: {energia:.4f} Hartree ({energia * HARTREE_PARA_EV:.2f} eV)")
    print(f"    - Primeira energia de ionização: {e_ion * HARTREE_PARA_EV:.2f} eV")
    
    # 2. Modelagem de Fusão Nuclear
    print("\n[2] Iniciando Modelagem de Fusão Nuclear...")
    modelo_fu = ModeloFusaoHelio3()
    
    # Exibir detalhes das reações (Rede Completa)
    reacoes_lista = ['D-He3', 'He3-He3', 'D-T', 'D-D_n', 'D-D_p', 'T-He3']
    print("    Rede de Reações e Balanço Energético:")
    for r in reacoes_lista:
        info = modelo_fu.balanco_energetico_detalhado(r)
        print(f"    - {info['equacao']:<25} | Q = {info['q_value_mev']:>6.2f} MeV")
    
    t_alvo = 100.0 # keV
    reat_dhe3 = modelo_fu.reatividade_bosch_hale(t_alvo, 'D-He3')
    print(f"\n    Reatividade D-He3 a {t_alvo} keV: {reat_dhe3:.2e} m^3/s")
    
    # 3. Visualização
    print("\n[3] Gerando Visualizações Científicas...")
    viz = VisualizadorHelio3()
    viz.plotar_densidade_atomica()
    viz.plotar_secoes_de_choque()
    viz.plotar_reatividade()
    print("    - Gráficos salvos com sucesso no diretório 'resultados/'.")
    
    print("\n" + "="*60)
    print("Simulação concluída com sucesso.")
    print("="*60)

if __name__ == "__main__":
    executar_simulacao()
