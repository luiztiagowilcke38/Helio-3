"""
Modelo de Fusão Nuclear envolvendo Hélio-3.
Calcula seções de choque, taxas de reação e rendimento energético.
Autor: Luiz Tiago Wilcke
"""
import numpy as np
from nucleo.fisica import CARGA_E, K_BOLTZMANN, Z_HELIO, massa_reduzida, M_PROTON, M_NEUTRON

class ModeloFusaoHelio3:
    def __init__(self):
        # Massas atômicas em u (u.m.a)
        self.massas = {
            'p': 1.007276,   # Próton
            'n': 1.008665,   # Nêutron
            'D': 2.014102,   # Deutério
            'T': 3.016049,   # Trítio
            'He3': 3.016029, # Hélio-3
            'He4': 4.002603  # Hélio-4 (Partícula alfa)
        }
        
        # Fatores-S (MeV-barn)
        self.s_fatores = {
            'D-He3': 5.9,
            'He3-He3': 5.0,
            'D-T': 11.7,
            'D-D_n': 0.055, # Ramo nêutron
            'D-D_p': 0.055, # Ramo próton
            'T-He3': 0.1    # Aproximado
        }

    def calcular_q_value(self, reagentes, produtos):
        """
        Calcula o valor Q da reação usando o defeito de massa: Q = (m_inicial - m_final) * c^2
        Retorna Q em MeV.
        """
        m_inicial = sum(self.massas[r] for r in reagentes)
        m_final = sum(self.massas[p] for p in produtos)
        defeito_massa = m_inicial - m_final
        # 1 u = 931.494 MeV/c^2
        q_mev = defeito_massa * 931.494
        return q_mev

    def fator_gamow(self, energia_ev, m_red, z1, z2):
        """Calcula o fator de penetração da barreira de Coulomb (Gamow)."""
        mu = m_red / 1.66053906660e-27
        e_kev = energia_ev / 1000.0
        return 31.29 * z1 * z2 * np.sqrt(mu / e_kev)

    def secao_de_choque(self, energia_ev, reacao='D-He3'):
        """Seção de choque sigma(E) = (S/E) * exp(-G/sqrt(E))"""
        if energia_ev <= 0: return 0
        
        # Mapeamento para nomes de reagentes internos
        chave_reagentes = reacao.split('-')
        nomes_massas = [r.split('_')[0] for r in chave_reagentes]
        
        m_r = [self.massas[n] * 1.6605e-27 for n in nomes_massas]
        mu = massa_reduzida(m_r[0], m_r[1])
        
        z_map = {'p': 1, 'n': 0, 'D': 1, 'T': 1, 'He3': 2, 'He4': 2}
        z1 = z_map[nomes_massas[0]]
        z2 = z_map[nomes_massas[1]]
        
        g = self.fator_gamow(energia_ev, mu, z1, z2)
        s_mev_barn = self.s_fatores.get(reacao, 0.1)
        s_barn_ev = s_mev_barn * 1e6
        
        sigma = (s_barn_ev / energia_ev) * np.exp(-g)
        return sigma

    def reatividade_bosch_hale(self, t_kev, reacao='D-He3'):
        """Aproximação da reatividade <sigma v> centralizada."""
        barreiras = {
            'D-He3': 19.9,
            'He3-He3': 40.0,
            'D-T': 18.7,
            'D-D_n': 19.7,
            'D-D_p': 19.7
        }
        b = barreiras.get(reacao, 20.0)
        escala = 1e-22 if 'He3' not in reacao else (1e-22 if reacao == 'D-He3' else 1e-25)
        return escala * (t_kev**(-2/3)) * np.exp(-b / (t_kev**(1/3)))

    def balanco_energetico_detalhado(self, reacao='D-He3'):
        """Retorna um dicionário com todos os detalhes da reação."""
        mapa_reacoes = {
            'D-He3': (['D', 'He3'], ['He4', 'p']),
            'He3-He3': (['He3', 'He3'], ['He4', 'p', 'p']),
            'D-T': (['D', 'T'], ['He4', 'n']),
            'D-D_n': (['D', 'D'], ['He3', 'n']),
            'D-D_p': (['D', 'D'], ['T', 'p']),
            'T-He3': (['T', 'He3'], ['He4', 'p', 'n']) # Um dos canais
        }
        
        reag, prod = mapa_reacoes.get(reacao, ([], []))
        if not reag: return None
            
        q = self.calcular_q_value(reag, prod)
        return {
            'reacao': reacao,
            'equacao': f"{' + '.join(reag)} -> {' + '.join(prod)}",
            'q_value_mev': q,
            'q_value_joule': q * 1.60218e-13
        }
