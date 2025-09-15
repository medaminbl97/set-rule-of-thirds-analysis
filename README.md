# Rule of Thirds – Eye Tracking Data Analysis

Dieses Projekt untersucht, inwiefern die fotografische **"Rule of Thirds"** die Blickaufmerksamkeit beeinflusst.  
Mit Hilfe von **Eye-Tracking-Daten** wurden Fixationspunkte analysiert, Clustering-Methoden angewandt und statistische Modelle trainiert, um visuelle Aufmerksamkeit in Abhängigkeit von Bildkomposition zu bewerten.

---

## 📂 Projektstruktur

- **analyse_rules_of_thirds.py** – Analyse-Skript zur Rule-of-Thirds-Überprüfung  
- **apply_kmeans.py** – Clustering der Fixationspunkte mit K-Means  
- **extract_clustering_data.py** – Extraktion von Merkmalen für Clustering  
- **extract_participant_data.py** – Verarbeitung und Aufbereitung der Teilnehmerdaten  
- **participants_answers.py** – Auswertung der Teilnehmerantworten (z. B. Präferenzen, Fragenbögen)  
- **trim_data.py** – Vorverarbeitung und Bereinigung der Eye-Tracking-Daten  

### 📊 Daten
- **combined_fixation_data.csv** – kombinierte Fixationsdaten aller Teilnehmer  
- **trimmed_data.csv** – bereinigte Fixationsdaten  
- **participant_data/** – Rohdaten einzelner Teilnehmer  

### 🧠 Modelle & Analysen
- **kmeans_clustering.m** – MATLAB-Skript für K-Means  
- **logistic_regression.m** – MATLAB-Skript für logistische Regression  
- **MLLogisticRegression.m** – Implementierung eines ML-Modells in MATLAB  
- **zeichneEntscheidungsschwelle.m** – Visualisierung der Entscheidungsgrenze  

### 📈 Visualisierungen
- **fixation_points_condition.png** – Fixationspunkte in Abhängigkeit der Bedingung  
- **kmeans_fixation_clusters.png** – Ergebnisse des K-Means-Clustering  
- **logistic_regression_decision_boundary.png** – Entscheidungsgrenze der logistischen Regression  

### 📑 Dokumentation & Ergebnisse
- **Poster.pptx** – Präsentationsposter (PowerPoint)  
- **PosterSET.pdf** – Wissenschaftliches Poster (PDF-Version)  
- **README.md** – Projektbeschreibung  
- **requirements.txt** – Python-Abhängigkeiten  

---

## 🔧 Installation

1. Repository klonen:
   ```bash
   git clone <repository-url>
   cd <repository-name>
