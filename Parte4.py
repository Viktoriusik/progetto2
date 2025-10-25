'''
Parte 4 – Integrazione OOP + NumPy

1. Aggiornare la classe Paziente inserendo un attributo risultati_analisi che sia un array NumPy contenente i valori numerici delle analisi svolte.
2. Creare un metodo statistiche_analisi() che calcoli:
3. Media dei valori
4. Minimo e massimo
5. Deviazione standard utilizzando NumPy.
'''
import numpy as np
class Paziente:
    def __init__(self, nome, cognome, codice_fiscale, eta, peso, analisi_effettuate, risultati_analisi):
        self.nome = nome
        self.cognome = cognome
        self.codice_fiscale = codice_fiscale
        self.eta = eta
        self.peso = peso
        self.analisi_effettuate = analisi_effettuate
        self.risultati_analisi = np.array(risultati_analisi)
    def statistiche_analisi(self):
        media = np.mean(self.risultati_analisi)
        valore_massimo = np.max(self.risultati_analisi)
        valore_minimo = np.min(self.risultati_analisi)
        deviazione_standard = np.std(self.risultati_analisi)
        return media, valore_massimo, valore_minimo, deviazione_standard