'''
Parte 3 – Uso di NumPy

1. Supponiamo che il centro raccolga i risultati di un certo esame per 10 pazienti.
2. Rappresentare i valori in un array NumPy.
3. Calcolare con NumPy: media, valore massimo, valore minimo e deviazione standard.
'''
import numpy as np
risultati = np.array([85, 120, 95, 180, 72, 40, 110, 65, 200, 88])
media = np.mean(risultati)
valore_massimo = np.max(risultati)
valore_minimo = np.min(risultati)
deviazione_standard = np.std(risultati)