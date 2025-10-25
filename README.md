Progetto 2

Scenario reale

Un centro di analisi mediche deve informatizzare parte della gestione dei pazienti, dei medici e dei referti di laboratorio. Si richiede la progettazione e la realizzazione di un programma in Python che permetta di gestire i dati in maniera strutturata, utilizzando programmazione a oggetti (OOP) e la libreria NumPy per l’elaborazione numerica dei dati clinici.

Parte 1 – Variabili e Tipi di Dati

1. Definire le variabili necessarie per rappresentare:
2. Nome, cognome e codice fiscale di un paziente (stringhe).
3. Età e peso del paziente (interi e float).
4. Lista delle analisi effettuate (lista di stringhe).

Esempio:

nome = "Mario"
cognome = "Rossi"
eta = 45
peso = 78.5
analisi = ["emocromo", "glicemia", "colesterolo"]

➡️ Scrivere almeno 3 pazienti diversi con queste variabili.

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

Parte 3 – Uso di NumPy

1. Supponiamo che il centro raccolga i risultati di un certo esame per 10 pazienti.
2. Rappresentare i valori in un array NumPy.
3. Calcolare con NumPy: media, valore massimo, valore minimo e deviazione standard.

Parte 4 – Integrazione OOP + NumPy

1. Aggiornare la classe Paziente inserendo un attributo risultati_analisi che sia un array NumPy contenente i valori numerici delle analisi svolte.
2. Creare un metodo statistiche_analisi() che calcoli:
3. Media dei valori
4. Minimo e massimo
5. Deviazione standard utilizzando NumPy.

Parte 5 – Applicazione completa

1. Creare un piccolo programma principale (main) che:
2. Inserisca almeno 3 medici e 5 pazienti.
3. Ogni paziente deve avere almeno 3 risultati di analisi.
4. Stampi la scheda di ogni paziente.
5. Mostri quale medico visita quale paziente.
6. Stampi le statistiche delle analisi per ciascun paziente.