'''
Parte 5 – Applicazione completa

1. Creare un piccolo programma principale (main) che:
2. Inserisca almeno 3 medici e 5 pazienti.
3. Ogni paziente deve avere almeno 3 risultati di analisi.
4. Stampi la scheda di ogni paziente.
5. Mostri quale medico visita quale paziente.
6. Stampi le statistiche delle analisi per ciascun paziente.
'''
from Parte2 import Medico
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
    def scheda_personale(self):
        nome_completo_paziente = f"{self.nome} {self.cognome}"
        return f"Il paziente {nome_completo_paziente}, codice fiscale {self.codice_fiscale}, di anni {self.eta} e peso {self.peso} kg, ha effettuato le seguenti analisi: {self.analisi_effettuate}."
    def statistiche_analisi(self):
        media = np.mean(self.risultati_analisi)
        valore_massimo = np.max(self.risultati_analisi)
        valore_minimo = np.min(self.risultati_analisi)
        deviazione_standard = np.std(self.risultati_analisi)
        return media, valore_massimo, valore_minimo, deviazione_standard
medico1 = Medico("Marco", "Ferri", "Cardiologo")
medico2 = Medico("Laura", "Bianchi", "Endocrinologa")
medico3 = Medico("Davide", "Conti", "Gastroenterologo")
paziente1 = Paziente("Giulia", "Rossi", "RSSGLI95A41H501U", 30, 58.1, ["Emocromo completo", "Glicemia", "Esame delle urine"], [5, 84, 102])
paziente2 = Paziente("Alessandro", "Greco", "GRCALS88B15F205V", 37, 74.3, ["Colesterolo totale", "Trigliceridi", "ECG"], [212, 145, 78])
paziente3 = Paziente("Natalia", "Ivanova", "IVNNTL90E45Z404T", 35, 62.5, ["Esame epatico (ALT, AST)", "Glicemia", "Ecografia addominale"], [38, 34, 95])
paziente4 = Paziente("Riccardo", "Moretti", "MRTRCR01T05G273K", 24, 81.7, ["Emocromo", "Esame delle feci", "Test celiachia"], [13, 0, 1])
paziente5 = Paziente("Elisa", "Marino", "MRNELS92C60F205G", 33, 65.9, ["TSH", "FT4", "Emoglobina glicata"], [3, 1, 5])
print("\n--- SCHEDE PERSONALI ---\n")
print(paziente1.scheda_personale())
print(paziente2.scheda_personale())
print(paziente3.scheda_personale())
print(paziente4.scheda_personale())
print(paziente5.scheda_personale())
print("\n--- MEDICO-PAZIENTE ---\n")
medico1.visita_paziente(paziente1)
medico1.visita_paziente(paziente2)
medico2.visita_paziente(paziente3)
medico2.visita_paziente(paziente4)
medico3.visita_paziente(paziente5)
print("\n--- STATISTICHE ANALISI ---\n")
pazienti = [paziente1, paziente2, paziente3, paziente4, paziente5]
for paziente in pazienti:
    media, valore_massimo, valore_minimo, deviazione_standard = paziente.statistiche_analisi()
    print(f"{paziente.nome} {paziente.cognome}:\n")
    print(f"Media: {media:.2f}")
    print(f"Massimo: {valore_massimo}")
    print(f"Minimo: {valore_minimo}")
    print(f"Deviazione Standard: {deviazione_standard:.2f}\n")