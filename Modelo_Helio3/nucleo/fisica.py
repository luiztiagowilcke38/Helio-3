"""
Módulo de Física Fundamental para o Projeto Helio-3.
Contém constantes universais e fórmulas básicas de conversão.
Autor: Luiz Tiago Wilcke
"""
import numpy as np

# Constantes Físicas (Unidades SI)
H_BARRA = 1.054571817e-34  # Constante de Planck reduzida [J.s]
M_ELETRO = 9.1093837e-31   # Massa do elétron [kg]
CARGA_E = 1.60217663e-19   # Carga elementar [C]
EPSILON_0 = 8.85418781e-12 # Permissividade do vácuo [F/m]
K_BOLTZMANN = 1.380649e-23 # Constante de Boltzmann [J/K]
M_PROTON = 1.6726219e-27   # Massa do próton [kg]
M_NEUTRON = 1.6749275e-27  # Massa do nêutron [kg]

# Unidades Atômicas (u.a.)
HARTREE_PARA_EV = 27.211386  # 1 Hartree = 27.211 eV
RAIO_BOHR = 5.2917721e-11   # 1 u.a. de comprimento [m]

# Especificações do Hélio-3
Z_HELIO = 2
MASSA_HE3 = 2 * M_PROTON + M_NEUTRON # Massa aproximada do núcleo de He-3

def ev_para_joule(ev):
    """Converte energia de eV para Joules."""
    return ev * CARGA_E

def joule_para_ev(j):
    """Converte energia de Joules para eV."""
    return j / CARGA_E

def kelvin_para_kev(t_kelvin):
    """Converte temperatura de Kelvin para keV."""
    energia_joules = K_BOLTZMANN * t_kelvin
    return energia_joules / (CARGA_E * 1000.0)

def kev_para_kelvin(t_kev):
    """Converte temperatura de keV para Kelvin."""
    energia_joules = t_kev * 1000.0 * CARGA_E
    return energia_joules / K_BOLTZMANN

def massa_reduzida(m1, m2):
    """Calcula a massa reduzida de um sistema de dois corpos."""
    return (m1 * m2) / (m1 + m2)
