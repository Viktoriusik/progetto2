'''
Parte 2 – Classi e OOP

1. Creare una classe Paziente con:
2. Attributi: nome, cognome, codice_fiscale, eta, peso, analisi_effettuate.
3. Metodo scheda_personale() che restituisca una stringa con i dati principali del paziente.
4. Creare una classe Medico con:
5. Attributi: nome, cognome, specializzazione.
6. Metodo visita_paziente(paziente) che stampi quale medico sta visitando quale paziente.
7. Creare una classe Analisi che contenga:
8. Tipo di analisi (es. glicemia, colesterolo).
9. Risultato numerico.
10. Metodo valuta() che stabilisca se il valore è nella norma (criteri inventati da voi).
'''
class Paziente:

    def __init__(self, nome, cognome, codice_fiscale, eta, peso, analisi_effettuate):
        self.nome = nome
        self.cognome = cognome
        self.codice_fiscale = codice_fiscale
        self.eta = eta
        self.peso = peso
        self.analisi_effettuate = analisi_effettuate

    def scheda_personale(self):
        nome_completo_paziente = f"{self.nome} {self.cognome}"
        return f"Il paziente {nome_completo_paziente}, codice fiscale {self.codice_fiscale}, di anni {self.eta} e peso {self.peso} kg, ha effettuato le seguenti analisi: {self.analisi_effettuate}."

class Medico:

    def __init__(self, nome, cognome, specializzazione):
        self.nome = nome
        self.cognome = cognome
        self.specializzazione = specializzazione
    
    def visita_paziente(self, paziente):
        nome_completo_medico = f"{self.nome} {self.cognome}"
        nome_completo_paziente = f"{paziente.nome} {paziente.cognome}"
        print(f"Il Dott. {nome_completo_medico} sta visitando il paziente {nome_completo_paziente}.")

class Analisi:

    def __init__(self, tipo_analisi, risultato):
        self.tipo_analisi = tipo_analisi
        self.risultato = risultato

    def valuta(self):
        return 50 <= self.risultato <= 150