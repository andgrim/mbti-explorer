# app.py - MBTI EXPLORER - Versione Finale con Guida alle Relazioni
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import random

# ========== CONFIGURAZIONE ==========
st.set_page_config(
    page_title="MBTI Explorer | Strumento di Autoconoscenza",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS per font più piccolo nelle metriche
st.markdown("""
<style>
    .small-metric .stMetric {
        font-size: 14px !important;
    }
    .small-metric .stMetric label {
        font-size: 12px !important;
    }
    .small-metric .stMetric div[data-testid="stMetricValue"] {
        font-size: 20px !important;
    }
</style>
""", unsafe_allow_html=True)

# ========== DEFINIZIONI GLOBALI ==========
MBTI_OPTIONS = [
    'INTJ', 'INTP', 'ENTJ', 'ENTP',
    'INFJ', 'INFP', 'ENFJ', 'ENFP',
    'ISTJ', 'ISFJ', 'ESTJ', 'ESFJ',
    'ISTP', 'ISFP', 'ESTP', 'ESFP'
]

VARIANT_OPTIONS = ["Assertivo", "Turbolento"]

# ========== FUNZIONI ==========
def get_personality_name(mbti_type):
    """Nomi popolari da 16Personalities.com (non ufficiali)"""
    names = {
        'INTJ': "Architetto", 'INTP': "Logico", 'ENTJ': "Comandante", 'ENTP': "Innovatore",
        'INFJ': "Avvocato", 'INFP': "Mediatore", 'ENFJ': "Protagonista", 'ENFP': "Campione",
        'ISTJ': "Logistico", 'ISFJ': "Difensore", 'ESTJ': "Esecutivo", 'ESFJ': "Console",
        'ISTP': "Virtuoso", 'ISFP': "Avventuriero", 'ESTP': "Imprenditore", 'ESFP': "Intrattenitore"
    }
    return names.get(mbti_type, mbti_type)

def get_personality_description(mbti_type):
    """Descrizioni basate su interpretazioni popolari - CON DISCLAIMER"""
    descriptions = {
        'INTJ': {
            "nome": "Architetto (INTJ)",
            "descrizione": "Gli INTJ sono spesso descritti come pensatori strategici con mente analitica e forte determinazione.",
            "punti_di_forza": ["Pensiero strategico", "Capacità analitica", "Determinazione", "Indipendenza"],
            "sfide": ["Possibile eccessiva critica", "Difficoltà con l'espressione emotiva", "Perfezionismo"],
            "comunicazione_consigli": "Parla in modo diretto e logico, fornisci dati concreti",
            "carriere_tipiche": "Ricerca, ingegneria, pianificazione strategica",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'INTP': {
            "nome": "Logico (INTP)",
            "descrizione": "Gli INTP sono spesso ritratti come filosofi e inventori con mente curiosa che cerca di comprendere principi fondamentali.",
            "punti_di_forza": ["Creatività logica", "Flessibilità mentale", "Amore per la conoscenza"],
            "sfide": ["Procrastinazione", "Difficoltà con routine", "Dettagli pratici"],
            "comunicazione_consigli": "Sii aperto a discussioni teoriche, evita pressioni emotive",
            "carriere_tipiche": "Ricerca, sviluppo software, analisi",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'INFJ': {
            "nome": "Avvocato (INFJ)",
            "descrizione": "Gli INFJ sono spesso descritti come idealisti riservati ma carismatici, guidati da valori profondi.",
            "punti_di_forza": ["Empatia", "Visione creativa", "Determinazione"],
            "sfide": ["Perfezionismo", "Sensibilità alla critica", "Sovraccarico"],
            "comunicazione_consigli": "Mostra autenticità, parla di valori e significati",
            "carriere_tipiche": "Consulenza, scrittura, insegnamento",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'INFP': {
            "nome": "Mediatore (INFP)",
            "descrizione": "SGli INFP sono spesso ritratti come idealisti poetici guidati dai propri valori.",
            "punti_di_forza": ["Empatia", "Creatività", "Autenticità"],
            "sfide": ["Sensibilità eccessiva", "Difficoltà con conflitti", "Auto-critica"],
            "comunicazione_consigli": "Sii gentile e autentico, evita critiche dirette",
            "carriere_tipiche": "Arte, scrittura, psicologia",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ISTJ': {
            "nome": "Logistico (ISTJ)",
            "descrizione": "Gli ISTJ sono spesso presentati come pratici e responsabili che valorizzano tradizione e affidabilità.",
            "punti_di_forza": ["Affidabilità", "Organizzazione", "Responsabilità"],
            "sfide": ["Possibile rigidità", "Resistenza al cambiamento"],
            "comunicazione_consigli": "Sii puntuale e preciso, mantieni le promesse",
            "carriere_tipiche": "Amministrazione, contabilità, gestione",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ISFJ': {
            "nome": "Difensore (ISFJ)",
            "descrizione": "Gli ISFJ sono spesso descritti come protettori dedicati e premurosi.",
            "punti_di_forza": ["Lealtà", "Praticità", "Sensibilità"],
            "sfide": ["Difficoltà a dire di no", "Possibile resistenza al cambiamento"],
            "comunicazione_consigli": "Mostra apprezzamento, sii rispettoso",
            "carriere_tipiche": "Assistenza sanitaria, insegnamento, servizi sociali",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ISTP': {
            "nome": "Virtuoso (ISTP)",
            "descrizione": "Gli ISTP sono spesso ritratti come pragmatici e abili nel risolvere problemi pratici.",
            "punti_di_forza": ["Praticità", "Calma sotto pressione", "Competenza tecnica"],
            "sfide": ["Impulsività", "Difficoltà con impegni a lungo termine"],
            "comunicazione_consigli": "Sii diretto, concentrati su soluzioni pratiche",
            "carriere_tipiche": "Tecnica, meccanica, emergenza",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ISFP': {
            "nome": "Avventuriero (ISFP)",
            "descrizione": "Gli ISFP sono spesso descritti come artisti flessibili e sensibili alle esperienze.",
            "punti_di_forza": ["Creatività", "Sensibilità", "Adattabilità"],
            "sfide": ["Timidezza", "Evitamento dei conflitti"],
            "comunicazione_consigli": "Sii autentico, apprezza la loro sensibilità artistica",
            "carriere_tipiche": "Arte, design, musica",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ESTP': {
            "nome": "Imprenditore (ESTP)",
            "descrizione": "Gli ESTP sono spesso presentati come energici e orientati all'azione.",
            "punti_di_forza": ["Energia", "Persuasione", "Adattabilità"],
            "sfide": ["Impulsività", "Impatienza"],
            "comunicazione_consigli": "Sii dinamico, concentrati sul presente",
            "carriere_tipiche": "Vendite, imprenditoria, sport",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ESFP': {
            "nome": "Intrattenitore (ESFP)",
            "descrizione": "Gli ESFP sono spesso ritratti come spontanei ed entusiasti della vita sociale.",
            "punti_di_forza": ["Energia", "Carisma", "Ottimismo"],
            "sfide": ["Possibile disorganizzazione", "Sensibilità alla critica"],
            "comunicazione_consigli": "Sii vivace e positivo, apprezza il loro entusiasmo",
            "carriere_tipiche": "Intrattenimento, eventi, relazioni pubbliche",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ENFP': {
            "nome": "Campione (ENFP)",
            "descrizione": "Gli ENFP sono spesso descritti come entusiasti e creativi, sempre alla ricerca di nuove possibilità.",
            "punti_di_forza": ["Creatività", "Energia", "Empatia"],
            "sfide": ["Disorganizzazione", "Sensibilità al rifiuto"],
            "comunicazione_consigli": "Sii aperto a nuove idee, apprezza la loro creatività",
            "carriere_tipiche": "Consulenza, creatività, comunicazione",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ENTP': {
            "nome": "Innovatore (ENTP)",
            "descrizione": "Gli ENTP sono spesso ritratti come inventori intelligenti che amano le sfide intellettuali.",
            "punti_di_forza": ["Creatività", "Intelligenza", "Curiosità"],
            "sfide": ["Possibile insensibilità", "Impazienza"],
            "comunicazione_consigli": "Sfidali intellettualmente, sii aperto al dibattito",
            "carriere_tipiche": "Imprenditoria, innovazione, consulenza",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ESTJ': {
            "nome": "Esecutivo (ESTJ)",
            "descrizione": "Gli ESTJ sono spesso presentati come organizzatori efficaci che gestiscono con competenza.",
            "punti_di_forza": ["Organizzazione", "Lealtà", "Determinazione"],
            "sfide": ["Possibile rigidità", "Insensibilità"],
            "comunicazione_consigli": "Sii diretto e organizzato, rispetta le strutture",
            "carriere_tipiche": "Gestione, amministrazione, organizzazione",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ESFJ': {
            "nome": "Console (ESFJ)",
            "descrizione": "Gli ESFJ sono spesso descritti come socievoli e premurosi, attenti alle esigenze degli altri.",
            "punti_di_forza": ["Socievolezza", "Affidabilità", "Empatia"],
            "sfide": ["Sensibilità al conflitto", "Bisogno di approvazione"],
            "comunicazione_consigli": "Sii caloroso e rispettoso, apprezza il loro supporto",
            "carriere_tipiche": "Insegnamento, assistenza, risorse umane",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ENFJ': {
            "nome": "Protagonista (ENFJ)",
            "descrizione": "Gli ENFJ sono spesso ritratti come leaders carismatici e ispiratori.",
            "punti_di_forza": ["Carisma", "Empatia", "Persuasione"],
            "sfide": ["Sensibilità alla critica", "Perfezionismo"],
            "comunicazione_consigli": "Sii autentico, parla di valori e crescita",
            "carriere_tipiche": "Leadership, insegnamento, coaching",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        },
        'ENTJ': {
            "nome": "Comandante (ENTJ)",
            "descrizione": "Gli ENTJ sono spesso descritti come leaders determinati e strategicamente abili.",
            "punti_di_forza": ["Leadership", "Determinazione", "Efficienza"],
            "sfide": ["Testardaggine", "Possibile insensibilità"],
            "comunicazione_consigli": "Sii diretto e competente, presenta fatti concreti",
            "carriere_tipiche": "Leadership aziendale, consulenza, pianificazione",
            "fonte_note": "Nomi e descrizioni ispirati a 16Personalities.com"
        }
    }
    return descriptions.get(mbti_type, {
        "nome": f"{mbti_type}",
        "descrizione": "Personalità unica con caratteristiche distintive.",
        "punti_di_forza": ["Adattabilità", "Creatività", "Determinazione"],
        "sfide": ["Nessuna sfida specifica identificata"],
        "comunicazione_consigli": "Comunicazione aperta e rispettosa",
        "carriere_tipiche": "Varie possibilità professionali",
        "fonte_note": "Descrizione generica"
    })

def calculate_mbti():
    """Calcola il tipo MBTI dai punteggi"""
    traits = []
    
    ei_score = st.session_state.trait_scores['E'] - st.session_state.trait_scores['I']
    traits.append('E' if ei_score > 0 else 'I')
    
    sn_score = st.session_state.trait_scores['S'] - st.session_state.trait_scores['N']
    traits.append('S' if sn_score > 0 else 'N')
    
    tf_score = st.session_state.trait_scores['T'] - st.session_state.trait_scores['F']
    traits.append('T' if tf_score > 0 else 'F')
    
    jp_score = st.session_state.trait_scores['J'] - st.session_state.trait_scores['P']
    traits.append('J' if jp_score > 0 else 'P')
    
    mbti_type = ''.join(traits)
    
    answered = [a for a in st.session_state.answers.values() if a is not None]
    if answered:
        confidence_score = sum([abs(score) for score in answered]) / len(answered)
        variant = "Assertivo" if confidence_score >= 1.5 else "Turbolento"
    else:
        variant = "Assertivo"
    
    return mbti_type, variant

def record_answer(score):
    """Registra la risposta"""
    affermazione = affermazioni[st.session_state.current_question]
    st.session_state.answers[affermazione['id']] = score
    
    trait_pair = affermazione['trait'].split("/")
    positive_trait = trait_pair[0] if affermazione['positive'] == trait_pair[0] else trait_pair[1]
    negative_trait = trait_pair[1] if positive_trait == trait_pair[0] else trait_pair[0]
    
    if score > 0:
        st.session_state.trait_scores[positive_trait] += abs(score)
    elif score < 0:
        st.session_state.trait_scores[negative_trait] += abs(score)
    
    if st.session_state.current_question < len(affermazioni) - 1:
        st.session_state.current_question += 1
        st.rerun()
    else:
        st.session_state.mbti_result = calculate_mbti()
        st.session_state.test_phase = "results"
        st.rerun()

def reset_test():
    """Resetta il test ma mantiene le opzioni di selezione diretta"""
    # Salva le selezioni dirette se presenti
    pre_selected_mbti = st.session_state.get("pre_selected_mbti", "--- Seleziona ---")
    pre_selected_variant = st.session_state.get("pre_selected_variant", "--- Seleziona ---")
    
    # Cancella tutto lo stato
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    
    # Ripristina le selezioni dirette
    if pre_selected_mbti != "--- Seleziona ---":
        st.session_state.pre_selected_mbti = pre_selected_mbti
    if pre_selected_variant != "--- Seleziona ---":
        st.session_state.pre_selected_variant = pre_selected_variant
    
    # Re-inizializza lo stato base
    st.session_state.test_phase = "test"
    st.session_state.answers = {}
    st.session_state.current_question = 0
    st.session_state.trait_scores = {
        'E': 0, 'I': 0, 'S': 0, 'N': 0,
        'T': 0, 'F': 0, 'J': 0, 'P': 0
    }
    st.session_state.mbti_result = None
    
    st.rerun()

def go_to_relationships_guide():
    """Vai alla guida alle relazioni"""
    st.session_state.test_phase = "relationships"
    st.rerun()

def get_relationship_tips(your_type, other_type):
    """Suggerimenti per le relazioni basati su teorie popolari"""
    tips = {
        'E': ["Organizza attività sociali", "Condividi esperienze"],
        'I': ["Rispetta i tempi di solitudine", "Crea momenti intimi"],
        'S': ["Apprezza i dettagli pratici", "Sii concreto"],
        'N': ["Esplora idee insieme", "Parla di possibilità"],
        'T': ["Sii logico nelle discussioni", "Apprezza la competenza"],
        'F': ["Mostra empatia", "Valorizza l'armonia"],
        'J': ["Rispetta i piani", "Sii affidabile"],
        'P': ["Sii flessibile", "Apprezza la spontaneità"]
    }
    
    your_tips = [tips[letter] for letter in your_type]
    other_tips = [tips[letter] for letter in other_type]
    
    return {
        "tu": your_tips,
        "altro": other_tips,
        "consiglio": f"Come {your_type}, potresti apprezzare: {', '.join([t[0] for t in your_tips])}. Con {other_type}, ricorda che potrebbe apprezzare: {', '.join([t[0] for t in other_tips])}."
    }

# ========== INIZIALIZZAZIONE ==========
if 'test_phase' not in st.session_state:
    st.session_state.test_phase = "welcome"
if 'answers' not in st.session_state:
    st.session_state.answers = {}
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'trait_scores' not in st.session_state:
    st.session_state.trait_scores = {
        'E': 0, 'I': 0, 'S': 0, 'N': 0,
        'T': 0, 'F': 0, 'J': 0, 'P': 0
    }
if 'mbti_result' not in st.session_state:
    st.session_state.mbti_result = None

# ========== AFFERMAZIONI ==========
affermazioni = [
    {"id": 1, "text": "Mi ricarico stando in compagnia di altre persone", "trait": "E/I", "positive": "E"},
    {"id": 2, "text": "Dopo una giornata intensa, preferisco stare da solo", "trait": "E/I", "positive": "I"},
    {"id": 3, "text": "Trovo facile conversare con estranei", "trait": "E/I", "positive": "E"},
    {"id": 4, "text": "Mi sento a mio agio al centro dell'attenzione", "trait": "E/I", "positive": "E"},
    {"id": 5, "text": "Preferisco feste con molte persone", "trait": "E/I", "positive": "E"},
    {"id": 6, "text": "Ho bisogno di tempo da solo per ricaricarmi", "trait": "E/I", "positive": "I"},
    {"id": 7, "text": "Parlo volentieri dei miei sentimenti", "trait": "E/I", "positive": "E"},
    {"id": 8, "text": "Mi sento più me stesso quando sono da solo", "trait": "E/I", "positive": "I"},
    {"id": 9, "text": "Mi annoio quando sono solo troppo tempo", "trait": "E/I", "positive": "E"},
    {"id": 10, "text": "Preferisco ascoltare che parlare", "trait": "E/I", "positive": "I"},
    {"id": 11, "text": "Mi piace essere circondato da persone", "trait": "E/I", "positive": "E"},
    {"id": 12, "text": "Rifletto prima di esprimere opinioni", "trait": "E/I", "positive": "I"},
    {"id": 13, "text": "Trovo stimolanti gli ambienti affollati", "trait": "E/I", "positive": "E"},
    {"id": 14, "text": "Mi sento sopraffatto da troppe interazioni", "trait": "E/I", "positive": "I"},
    {"id": 15, "text": "Condividere esperienze mi rende felice", "trait": "E/I", "positive": "E"},
    {"id": 16, "text": "Mi baso più su fatti concreti che su teorie astratte", "trait": "S/N", "positive": "S"},
    {"id": 17, "text": "Mi piace immaginare scenari e possibilità future", "trait": "S/N", "positive": "N"},
    {"id": 18, "text": "Noto i dettagli pratici che altri potrebbero trascurare", "trait": "S/N", "positive": "S"},
    {"id": 19, "text": "Mi fido spesso del mio intuito quando prendo decisioni", "trait": "S/N", "positive": "N"},
    {"id": 20, "text": "Mi concentro su quello che sta accadendo qui e ora", "trait": "S/N", "positive": "S"},
    {"id": 21, "text": "Mi affascinano idee innovative e visionarie", "trait": "S/N", "positive": "N"},
    {"id": 22, "text": "Preferisco seguire procedure già collaudate e sicure", "trait": "S/N", "positive": "S"},
    {"id": 23, "text": "Cerco spesso significati nascosti o simbolici nelle situazioni", "trait": "S/N", "positive": "N"},
    {"id": 24, "text": "Apprezzo le soluzioni pratiche e immediate", "trait": "S/N", "positive": "S"},
    {"id": 25, "text": "Mi interessano teorie complesse e concetti astratti", "trait": "S/N", "positive": "N"},
    {"id": 26, "text": "Mi fido più della mia esperienza diretta che delle ipotesi", "trait": "S/N", "positive": "S"},
    {"id": 27, "text": "Vedo prima il quadro generale e poi mi concentro sui dettagli", "trait": "S/N", "positive": "N"},
    {"id": 28, "text": "Preferisco avere risultati concreti e tangibili", "trait": "S/N", "positive": "S"},
    {"id": 29, "text": "Mi piace immaginare e speculare su come potrebbe essere il futuro", "trait": "S/N", "positive": "N"},
    {"id": 30, "text": "Sono bravo a ricordare fatti specifici e dati precisi", "trait": "S/N", "positive": "S"},
    {"id": 31, "text": "Prendo decisioni basate sulla logica", "trait": "T/F", "positive": "T"},
    {"id": 32, "text": "Considero i sentimenti degli altri", "trait": "T/F", "positive": "F"},
    {"id": 33, "text": "La verità è più importante della gentilezza", "trait": "T/F", "positive": "T"},
    {"id": 34, "text": "Mantengo l'armonia nei rapporti", "trait": "T/F", "positive": "F"},
    {"id": 35, "text": "Analizzo situazioni in modo razionale", "trait": "T/F", "positive": "T"},
    {"id": 36, "text": "Sono sensibile agli stati d'animo", "trait": "T/F", "positive": "F"},
    {"id": 37, "text": "La coerenza logica è importante", "trait": "T/F", "positive": "T"},
    {"id": 38, "text": "Mi sento a disagio a criticare", "trait": "T/F", "positive": "F"},
    {"id": 39, "text": "Valuto le persone per competenze", "trait": "T/F", "positive": "T"},
    {"id": 40, "text": "Apprezzo l'empatia", "trait": "T/F", "positive": "F"},
    {"id": 41, "text": "Decisioni basate su fatti, non emozioni", "trait": "T/F", "positive": "T"},
    {"id": 42, "text": "Mi immedesimo nelle situazioni emotive", "trait": "T/F", "positive": "F"},
    {"id": 43, "text": "Preferisco critica costruttiva", "trait": "T/F", "positive": "T"},
    {"id": 44, "text": "Evito conflitti che feriscono sentimenti", "trait": "T/F", "positive": "F"},
    {"id": 45, "text": "L'obiettività è fondamentale", "trait": "T/F", "positive": "T"},
    {"id": 46, "text": "Pianifico le mie attività in anticipo", "trait": "J/P", "positive": "J"},
    {"id": 47, "text": "Preferisco mantenere le mie opzioni aperte", "trait": "J/P", "positive": "P"},
    {"id": 48, "text": "Mi sento a mio agio con scadenze e programmi definiti", "trait": "J/P", "positive": "J"},
    {"id": 49, "text": "Apprezzo poter cambiare piano all'ultimo momento", "trait": "J/P", "positive": "P"},
    {"id": 50, "text": "Mi piace fare liste di cose da fare", "trait": "J/P", "positive": "J"},
    {"id": 51, "text": "Trovo stimolante quando succede qualcosa di inaspettato", "trait": "J/P", "positive": "P"},
    {"id": 52, "text": "Completo un progetto prima di iniziarne un altro", "trait": "J/P", "positive": "J"},
    {"id": 53, "text": "Lavoro spesso su più cose contemporaneamente", "trait": "J/P", "positive": "P"},
    {"id": 54, "text": "Mi sento soddisfatto quando porto a termine i miei piani", "trait": "J/P", "positive": "J"},
    {"id": 55, "text": "Apprezzo poter improvvisare e adattarmi al momento", "trait": "J/P", "positive": "P"},
    {"id": 56, "text": "Preferisco chiarezza e definizione nei miei impegni", "trait": "J/P", "positive": "J"},
    {"id": 57, "text": "Mi annoio facilmente con routine troppo rigide", "trait": "J/P", "positive": "P"},
    {"id": 58, "text": "Organizzo le mie cose in modo ordinato e sistematico", "trait": "J/P", "positive": "J"},
    {"id": 59, "text": "Trovo che un po' di disordine possa stimolare la creatività", "trait": "J/P", "positive": "P"},
    {"id": 60, "text": "Mi stressa non avere un piano definito", "trait": "J/P", "positive": "J"}
]

if 'affermazioni_shuffled' not in st.session_state:
    random.shuffle(affermazioni)
    st.session_state.affermazioni_shuffled = affermazioni
else:
    affermazioni = st.session_state.affermazioni_shuffled

# ========== INTERFACCIA - PAGINA DI BENVENUTO ==========
if st.session_state.test_phase == "welcome":
    st.title("🧠 MBTI Explorer")
    st.markdown("### Uno strumento per l'autoconoscenza e le relazioni")
    
    st.divider()
    
    # DISCLAIMER IMPORTANTE
    with st.container():
        st.warning("""
        ## ⚠️ IMPORTANTE - LEGGERE PRIMA DI PROCEDERE
        
        Questo strumento è basato sul **modello popolare del MBTI**, non sulla versione ufficiale.
        
        **Cosa devi sapere:**
        
        1. **Non è uno strumento scientifico** - È per esplorazione personale
        2. **Il MBTI ufficiale** non fornisce indicatori di compatibilità
        3. **Le descrizioni** sono interpretazioni popolari, non profili psicologici
        4. **Le "compatibilità"** sono teorie speculative senza basi scientifiche
        
        **Fonti di ispirazione:**
        - Nomi dei tipi da 16Personalities.com (non affiliato al MBTI ufficiale)
        - Teorie sulla comunicazione tra tipi di personalità
        - Letteratura divulgativa sulla psicologia della personalità
        
        **Non affiliato con:** Myers-Briggs Foundation, CAPT, o qualsiasi ente ufficiale MBTI®
        """)
    
    st.divider()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("🚀 Inizia l'esplorazione", type="primary", use_container_width=True):
            st.session_state.test_phase = "test"
            st.rerun()
    
    st.divider()
    
    # Opzione per saltare direttamente
    st.subheader("⏭️ Conosci già il tuo tipo MBTI?")
    
    col_a, col_b, col_c = st.columns([2, 1, 2])
    
    with col_a:
        selected_mbti = st.selectbox(
            "Seleziona il tuo tipo MBTI:",
            ["--- Seleziona ---"] + MBTI_OPTIONS,
            key="pre_selected_mbti"
        )
    
    with col_b:
        selected_variant = st.selectbox(
            "Variante:",
            ["--- Seleziona ---"] + VARIANT_OPTIONS,
            key="pre_selected_variant"
        )
    
    with col_c:
        st.write("")  # Spazio vuoto
        st.write("")  # Spazio vuoto
        if st.button("🎯 Vai alla tua analisi", 
                    use_container_width=True,
                    disabled=selected_mbti == "--- Seleziona ---" or selected_variant == "--- Seleziona ---"):
            st.session_state.mbti_result = (selected_mbti, selected_variant)
            st.session_state.trait_scores = {
                'E': 10 if selected_mbti[0] == 'E' else 2,
                'I': 10 if selected_mbti[0] == 'I' else 2,
                'S': 10 if selected_mbti[1] == 'S' else 2,
                'N': 10 if selected_mbti[1] == 'N' else 2,
                'T': 10 if selected_mbti[2] == 'T' else 2,
                'F': 10 if selected_mbti[2] == 'F' else 2,
                'J': 10 if selected_mbti[3] == 'J' else 2,
                'P': 10 if selected_mbti[3] == 'P' else 2
            }
            st.session_state.test_phase = "results"
            st.rerun()
    
    st.divider()
    
    # Informazioni aggiuntive
    with st.expander("📚 Per saperne di più sul MBTI"):
        st.write("""
        **Cos'è il MBTI (Myers-Briggs Type Indicator)?**
        
        Il MBTI® è uno strumento di autovalutazione sviluppato da Isabel Briggs Myers 
        e Katharine Cook Briggs, basato sulle teorie di Carl Jung.
        
        **Le 4 dicotomie:**
        1. **Energia**: Estroversione (E) vs Introversione (I)
        2. **Percezione**: Sensazione (S) vs Intuizione (N)
        3. **Decisione**: Pensiero (T) vs Sentimento (F)
        4. **Stile di vita**: Giudizio (J) vs Percezione (P)
        
        **Limitazioni importanti:**
        - Non misura abilità o intelligenza
        - Non è un test psicologico clinico
        - I tipi non sono "migliori" o "peggiori"
        - Le persone possono cambiare nel tempo
        
        **Per un uso professionale** del MBTI, cerca un praticante certificato.
        """)

# ========== INTERFACCIA - PARTE 1: TEST ==========
elif st.session_state.test_phase == "test":
    st.title("🧠 Esplora il tuo profilo MBTI")
    st.write("**60 affermazioni • Scala Likert 5 punti • Per autoconoscenza**")
    
    st.divider()
    
    progress = (st.session_state.current_question + 1) / len(affermazioni)
    st.write(f"**Domanda {st.session_state.current_question + 1} di {len(affermazioni)}**")
    st.progress(progress)
    
    affermazione = affermazioni[st.session_state.current_question]
    
    with st.container():
        st.markdown("---")
        st.subheader(f"Affermazione {st.session_state.current_question + 1}")
        st.markdown(f"### **{affermazione['text']}**")
        st.markdown("**Quanto ti senti d'accordo con questa affermazione?**")
        st.markdown("---")
    
    st.write("**Seleziona la tua risposta:**")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.button("😠\nPer nulla", key=f"p1_{affermazione['id']}", use_container_width=True):
            record_answer(-2)
    
    with col2:
        if st.button("🙁\nPoco", key=f"p2_{affermazione['id']}", use_container_width=True):
            record_answer(-1)
    
    with col3:
        if st.button("😐\nNeutrale", key=f"p3_{affermazione['id']}", use_container_width=True):
            record_answer(0)
    
    with col4:
        if st.button("🙂\nAbbastanza", key=f"p4_{affermazione['id']}", use_container_width=True):
            record_answer(1)
    
    with col5:
        if st.button("😄\nDel tutto", key=f"p5_{affermazione['id']}", use_container_width=True):
            record_answer(2)
    
    st.divider()
    nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
    
    with nav_col1:
        if st.session_state.current_question > 0:
            if st.button("← Indietro", key="back", use_container_width=True):
                st.session_state.current_question -= 1
                st.rerun()
    
    with nav_col2:
        st.write(f"Progresso: {int(progress*100)}%")
    
    with nav_col3:
        if st.button("Salta →", key="skip", use_container_width=True):
            if st.session_state.current_question < len(affermazioni) - 1:
                st.session_state.current_question += 1
                st.rerun()

# PARTE 2: RISULTATI CON DESCRIZIONI DETTAGLIATE
elif st.session_state.test_phase == "results":
    if st.session_state.mbti_result is None:
        st.session_state.mbti_result = calculate_mbti()
    
    mbti_type, variant = st.session_state.mbti_result
    descrizione = get_personality_description(mbti_type)
    
    st.title("🎉 Esplorazione Completata!")
    st.divider()
    
    with st.container():
        st.markdown(f"## Il tuo profilo secondo le interpretazioni popolari:")
        st.markdown(f"# **{mbti_type}**")
        st.markdown(f"### *{descrizione['nome']}*")
        
        if variant == "Assertivo":
            st.info(f"**Variante: {variant}** - Secondo 16Personalities.com")
        else:
            st.info(f"**Variante: {variant}** - Secondo 16Personalities.com")
        
        st.caption(f"*{descrizione['fonte_note']}*")
    
    st.divider()
    
    # SEZIONE PREFERENZE CON TESTO COMPLETO E FONT PIÙ PICCOLO
    st.subheader("📊 Le tue preferenze (basate sulle risposte)")
    
    # Funzione per ottenere la descrizione completa
    def get_full_description(letter, score):
        descriptions = {
            'E': ('Energia' ,'Estroversione'),
            'I': ('Energia','Introversione'),
            'S': ('Percezione','Sensazione'),
            'N': ( 'Percezione','Intuizione'),
            'T': ('Decisione' , 'Pensiero'),
            'F': ('Decisione' ,'Sentimento'),
            'J': ('Organizzazione','Giudizio'),
            'P': ('Organizzazione','Percezione')
        }
        return descriptions.get(letter, (letter, ''))
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        ei_score = st.session_state.trait_scores['E'] - st.session_state.trait_scores['I']
        pref = 'Estroversione' if ei_score > 0 else 'Introversione'
        full_name, description = get_full_description('E' if ei_score > 0 else 'I', ei_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, description, f"{abs(ei_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        sn_score = st.session_state.trait_scores['S'] - st.session_state.trait_scores['N']
        pref = 'Sensazione' if sn_score > 0 else 'Intuizione'
        full_name, description = get_full_description('S' if sn_score > 0 else 'N', sn_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, description, f"{abs(sn_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        tf_score = st.session_state.trait_scores['T'] - st.session_state.trait_scores['F']
        pref = 'Pensiero' if tf_score > 0 else 'Sentimento'
        full_name, description = get_full_description('T' if tf_score > 0 else 'F', tf_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, description, f"{abs(tf_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        jp_score = st.session_state.trait_scores['J'] - st.session_state.trait_scores['P']
        pref = 'Giudizio' if jp_score > 0 else 'Percezione'
        full_name, description = get_full_description('J' if jp_score > 0 else 'P', jp_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, description, f"{abs(jp_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    st.divider()
    
    # DESCRIZIONE DETTAGLIATA
    st.subheader("📖 Descrizione popolare")
    
    with st.container():
        st.markdown(f"**{descrizione['descrizione']}**")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### ✅ **Punti di forza spesso citati**")
            for punto in descrizione['punti_di_forza']:
                st.markdown(f"• {punto}")
        
        with col2:
            st.markdown("#### ⚠️ **Sfide potenziali menzionate**")
            for sfida in descrizione['sfide']:
                st.markdown(f"• {sfida}")
        
        st.markdown("---")
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.markdown("#### 💼 **Carriere spesso associate**")
            st.write(descrizione['carriere_tipiche'])
        
        with col4:
            st.markdown("#### 🗣️ **Comunicazione preferita**")
            st.write(descrizione['comunicazione_consigli'])
    
    st.divider()
    
    # Pulsanti azione
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Rifare l'esplorazione", use_container_width=True):
            reset_test()
    
    with col2:
        if st.button("💞 Guida alle Relazioni", type="primary", use_container_width=True):
            go_to_relationships_guide()
    
    with col3:
        report = f"""MBTI EXPLORER - RISULTATI
Tipo: {mbti_type}
Nome popolare: {descrizione['nome']}
Variante: {variant}
Descrizione: {descrizione['descrizione']}
Punti di forza: {', '.join(descrizione['punti_di_forza'])}
Sfide: {', '.join(descrizione['sfide'])}
Comunicazione preferita: {descrizione['comunicazione_consigli']}
Carriere associate: {descrizione['carriere_tipiche']}
Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}

NOTA: Questo è un profilo basato su interpretazioni popolari,
non su analisi psicologica professionale.
"""
        st.download_button(
            label="📥 Scarica profilo",
            data=report,
            file_name=f"mbti_profilo_{mbti_type}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    st.divider()
    
    # Opzione per modificare il profilo
    with st.expander("✏️ Modifica il tuo profilo"):
        st.write("Se vuoi esplorare un profilo diverso:")
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            new_mbti = st.selectbox(
                "Nuovo tipo MBTI:",
                MBTI_OPTIONS,
                index=MBTI_OPTIONS.index(mbti_type) if mbti_type in MBTI_OPTIONS else 0,
                key="edit_mbti"
            )
        
        with col_b:
            new_variant = st.selectbox(
                "Nuova variante:",
                VARIANT_OPTIONS,
                index=VARIANT_OPTIONS.index(variant) if variant in VARIANT_OPTIONS else 0,
                key="edit_variant"
            )
        
        if st.button("💾 Applica modifiche", type="secondary"):
            st.session_state.mbti_result = (new_mbti, new_variant)
            st.session_state.trait_scores = {
                'E': 10 if new_mbti[0] == 'E' else 2,
                'I': 10 if new_mbti[0] == 'I' else 2,
                'S': 10 if new_mbti[1] == 'S' else 2,
                'N': 10 if new_mbti[1] == 'N' else 2,
                'T': 10 if new_mbti[2] == 'T' else 2,
                'F': 10 if new_mbti[2] == 'F' else 2,
                'J': 10 if new_mbti[3] == 'J' else 2,
                'P': 10 if new_mbti[3] == 'P' else 2
            }
            st.rerun()

# PARTE 3: GUIDA ALLE RELAZIONI
elif st.session_state.test_phase == "relationships":
    mbti_type, variant = st.session_state.mbti_result
    
    st.title("💞 Guida alle Relazioni")
    st.write(f"Esplora le dinamiche relazionali con diversi tipi di personalità")
    st.caption(f"**Il tuo profilo: {mbti_type} ({get_personality_name(mbti_type)}) - {variant}**")
    
    # PULSANTI DI NAVIGAZIONE INLINE
    col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
    
    with col_nav1:
        if st.button("← Torna al profilo", use_container_width=True):
            st.session_state.test_phase = "results"
            st.rerun()
    
    with col_nav3:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state.test_phase = "welcome"
            st.rerun()
    
    st.divider()
    
    # SEZIONE: PERSONALITÀ COMPLEMENTARI
    st.subheader("🤝 Tipi spesso considerati complementari")
    
    # Matrice di complementarietà basata su teorie popolari
    complementary_matrix = {
        'INTJ': ['ENFP', 'ENTP', 'INFJ'],
        'INTP': ['ENTJ', 'ENFJ', 'ENFP'],
        'INFJ': ['ENFP', 'ENTP', 'INFP'],
        'INFP': ['ENFJ', 'ENTJ', 'INFJ'],
        'ENTJ': ['INTP', 'INFP', 'ENFP'],
        'ENTP': ['INTJ', 'INFJ', 'ISFJ'],
        'ENFJ': ['INFP', 'ISFP', 'INTP'],
        'ENFP': ['INFJ', 'INTJ', 'ISTJ'],
        'ISTJ': ['ESFP', 'ESTP', 'ENFP'],
        'ISFJ': ['ESFP', 'ESTP', 'ENTP'],
        'ESTJ': ['ISFP', 'INFP', 'ISTP'],
        'ESFJ': ['ISFP', 'ISTP', 'INTP'],
        'ISTP': ['ESFJ', 'ESTJ', 'ENFJ'],
        'ISFP': ['ESTJ', 'ESFJ', 'ENFJ'],
        'ESTP': ['ISFJ', 'ISTJ', 'INFJ'],
        'ESFP': ['ISTJ', 'ISFJ', 'INTJ']
    }
    
    complementari = complementary_matrix.get(mbti_type, [])
    
    if complementari:
        cols = st.columns(len(complementari))
        for idx, comp_type in enumerate(complementari):
            with cols[idx]:
                with st.container():
                    st.markdown(f"### {comp_type}")
                    st.markdown(f"**{get_personality_name(comp_type)}**")
    else:
        st.write("Nessuna complementarietà specifica nelle teorie popolari")
    
    st.info("""
    **Nota:** Queste complementarietà sono basate su teorie non scientifiche.
    Secondo alcune interpretazioni, i tipi con funzioni cognitive complementari 
    potrebbero bilanciarsi a vicenda (es: INTP con ENTJ, INFJ con ENFP).
    """)
    
    st.divider()
    
    # SEZIONE: DINAMICHE ASSERTIVO/TURBOLENTO
    st.subheader("⚖️ Dinamiche Assertivo/Turbolento nelle relazioni")
    
    with st.container():
        col_a, col_b, col_c = st.columns(3)
        
        with col_a:
            with st.container():
                st.markdown("### 🦁 Assertivo + Assertivo")
                st.markdown("""
                **Caratteristiche:**
                • Alta stabilità emotiva
                • Minor sensibilità allo stress
                • Comunicazione diretta
                • Potenziale stagnazione
                
                **Sfide:**
                • Minor crescita emotiva
                • Possibile mancanza di profondità
                """)
        
        with col_b:
            with st.container():
                st.markdown("### 🌊 Turbolento + Turbolento")
                st.markdown("""
                **Caratteristiche:**
                • Alta intensità emotiva
                • Grande profondità
                • Crescita personale reciproca
                • Sensibilità condivisa
                
                **Sfide:**
                • Potenziale instabilità
                • Conflitti emotivi frequenti
                """)
        
        with col_c:
            with st.container():
                st.markdown("### ⚡ Assertivo + Turbolento")
                st.markdown("""
                **Caratteristiche:**
                • Equilibrio naturale
                • Complementarietà emotiva
                • Stabilizzazione reciproca
                • Arricchimento reciproco
                
                **Vantaggi:**
                • Il più comune nelle coppie
                • Massimo potenziale di crescita
                """)
    
    st.warning("""
    **Disclaimer importante:** Queste dinamiche sono basate sul modello di 16Personalities.com
    e non su ricerche scientifiche. Ogni relazione è unica e dipende da molti fattori
    oltre alla personalità.
    """)
    
    st.divider()
    
    # SELEZIONE DEL TIPO DA ANALIZZARE
    st.subheader("🎯 Esplora le dinamiche con un tipo specifico")
    
    selected_other_type = st.selectbox(
        "Scegli un tipo MBTI:",
        ["--- Seleziona ---"] + MBTI_OPTIONS,
        key="selected_other_type"
    )
    
    if selected_other_type != "--- Seleziona ---":
        tips = get_relationship_tips(mbti_type, selected_other_type)
        
        st.divider()
        
        col1, col2 = st.columns(2)
        
        with col1:
            with st.container():
                st.markdown(f"### Il tuo profilo: **{mbti_type}**")
                st.markdown(f"*{get_personality_name(mbti_type)}*")
                st.markdown("**Nella relazione potresti apprezzare:**")
                for tip in tips["tu"]:
                    st.markdown(f"• {tip[0]}")
        
        with col2:
            with st.container():
                st.markdown(f"### Profilo selezionato: **{selected_other_type}**")
                st.markdown(f"*{get_personality_name(selected_other_type)}*")
                st.markdown("**Nella relazione potrebbe apprezzare:**")
                for tip in tips["altro"]:
                    st.markdown(f"• {tip[0]}")
        
        # DINAMICA ASSERTIVO/TURBOLENTO SPECIFICA
        st.divider()
        st.subheader(f"⚖️ Dinamica {variant} + ?")
        
        # Chiedi all'utente di selezionare la variante dell'altro tipo
        st.markdown("**Seleziona la variante dell'altra persona:**")
        other_variant = st.radio(
            f"La persona con tipo {selected_other_type} è:",
            ["Assertivo", "Turbolento"],
            horizontal=True,
            key="other_variant_select"
        )
        
        # Definizione delle dinamiche
        dynamics_info = {
            ("Assertivo", "Assertivo"): {
                "titolo": "🦁 Doppia Assertività",
                "descrizione": "Entrambi sicuri di sé e stabili emotivamente. Relazione con alta stabilità ma attenzione alla routine.",
                "punti_di_forza": [
                    "Alta stabilità emotiva",
                    "Minor sensibilità allo stress", 
                    "Comunicazione diretta e chiara",
                    "Decisioni rapide e sicure"
                ],
                "sfide": [
                    "Possibile mancanza di profondità emotiva",
                    "Rischio di stagnazione nella relazione",
                    "Minor esplorazione di emozioni complesse"
                ],
                "consigli": [
                    "Programmate regolarmente momenti di condivisione profonda",
                    "Esplorate insieme nuovi interessi e hobby",
                    "Create rituali che rompano la routine",
                    "Date spazio alla vulnerabilità reciproca"
                ]
            },
            ("Assertivo", "Turbolento"): {
                "titolo": "⚡ Complementarietà Perfetta",
                "descrizione": "Equilibrio naturale tra stabilità e profondità. L'Assertivo porta sicurezza, il Turbolento intensità emotiva.",
                "punti_di_forza": [
                    "Equilibrio perfetto tra stabilità e profondità",
                    "Crescita personale reciproca continua",
                    "Complementarietà emotiva naturale",
                    "Supporto bilanciato in ogni situazione"
                ],
                "sfide": [
                    "Differenze nell'approccio allo stress e alle critiche",
                    "Comunicazione che richiede adattamento",
                    "Diversi ritmi di elaborazione emotiva"
                ],
                "consigli": [
                    "Assertivo: sii paziente con la sensibilità del partner",
                    "Turbolento: apprezza la stabilità che ricevi",
                    "Create spazi separati per entrambi gli stili",
                    "Definite insieme strategie per gestire i conflitti"
                ]
            },
            ("Turbolento", "Turbolento"): {
                "titolo": "🌊 Doppia Intensità",
                "descrizione": "Relazione emotivamente ricca e profondamente connessa. Alta crescita personale ma anche alta intensità.",
                "punti_di_forza": [
                    "Profonda comprensione emotiva reciproca",
                    "Alta motivazione al miglioramento personale",
                    "Intensità e passione condivise",
                    "Supporto emotivo molto sensibile"
                ],
                "sfide": [
                    "Potenziale instabilità nelle situazioni stressanti",
                    "Conflitti emotivi più frequenti e intensi",
                    "Rischio di sovraccarico emotivo reciproco"
                ],
                "consigli": [
                    "Create routine e rituali stabilizzanti",
                    "Imparate tecniche di gestione dei conflitti",
                    "Celebrate regolarmente i successi e le piccole vittorie",
                    "Definite spazi di 'pausa emotiva' quando necessario"
                ]
            }
        }
        
        # Determina la chiave corretta (gestisce sia A-T che T-A come complementarietà)
        if variant == "Assertivo" and other_variant == "Turbolento":
            dynamic_key = ("Assertivo", "Turbolento")
        elif variant == "Turbolento" and other_variant == "Assertivo":
            dynamic_key = ("Assertivo", "Turbolento")  # Stessa dinamica
        else:
            dynamic_key = (variant, other_variant)
        
        if dynamic_key in dynamics_info:
            info = dynamics_info[dynamic_key]
            
            # Mostra il titolo e descrizione
            st.markdown(f"### {info['titolo']}")
            st.markdown(f"*{info['descrizione']}*")
            
            # Mostra punti di forza e sfide in colonne
            col_forza, col_sfide = st.columns(2)
            
            with col_forza:
                with st.container():
                    st.markdown("#### ✅ **Punti di Forza**")
                    for punto in info['punti_di_forza']:
                        st.markdown(f"• {punto}")
            
            with col_sfide:
                with st.container():
                    st.markdown("#### ⚠️ **Sfide da Considerare**")
                    for sfida in info['sfide']:
                        st.markdown(f"• {sfida}")
            
            st.divider()
            
            # Mostra consigli pratici
            st.markdown("#### 🎯 **Consigli Pratici per la Coppia**")
            for consiglio in info['consigli']:
                st.markdown(f"• {consiglio}")
            
            # Aggiungi nota sulle statistiche popolari
            st.divider()
            if dynamic_key == ("Assertivo", "Turbolento"):
                st.info("""
                **Statistiche popolari:** Secondo 16Personalities.com, circa il 68% delle coppie 
                di successo ha una combinazione Assertivo-Turbolento. Questa complementarietà 
                è spesso considerata la più equilibrata nelle teorie popolari.
                """)
        
        # ATTIVITÀ E LUOGHI DI INCONTRO
        st.divider()
        st.subheader("📍 Attività e luoghi per conoscersi meglio")
        
        meeting_categories = {
            'I': ["Biblioteche", "Caffè tranquilli", "Musei", "Parchi naturali", "Librerie specializzate"],
            'E': ["Eventi sociali", "Workshop interattivi", "Corsi di gruppo", "Festival culturali", "Aperitivi"],
            'S': ["Attività pratiche", "Corsi manuali/artigianato", "Mercati locali", "Escursioni guidate", "Degustazioni"],
            'N': ["Conferenze tematiche", "Gruppi di discussione filosofica", "Mostre d'arte contemporanea", "Seminari innovativi", "Eventi futuristici"],
            'T': ["Eventi tecnologici", "Gruppi di studio/logica", "Competizioni intellettuali", "Fiere scientifiche", "Club di dibattito"],
            'F': ["Attività di volontariato", "Gruppi di supporto emotivo", "Corsi creativi/artistici", "Eventi culturali comunitari", "Laboratori di crescita personale"],
            'J': ["Organizzazioni strutturate", "Corsi con programma definito", "Gruppi con obiettivi chiari", "Eventi pianificati", "Associazioni professionali"],
            'P': ["Eventi spontanei", "Incontri informali", "Riunioni aperte", "Social fluidi", "Workshop improvvisati"]
        }
        
        # Analisi delle preferenze comuni
        st.write("**Basandoti sulle vostre preferenze di personalità, potreste apprezzare:**")
        
        # Preferenze del tipo MBTI
        your_prefs = []
        for letter in mbti_type:
            your_prefs.extend(meeting_categories.get(letter, []))
        
        # Preferenze dell'altro tipo
        other_prefs = []
        for letter in selected_other_type:
            other_prefs.extend(meeting_categories.get(letter, []))
        
        # Trova interessi in comune
        common_interests = []
        for place in your_prefs:
            if place in other_prefs and place not in common_interests:
                common_interests.append(place)
        
        # Se pochi in comune, mostra una selezione mista
        if len(common_interests) < 3:
            # Prendi i primi 2-3 da ciascuna lista
            mixed_suggestions = your_prefs[:3] + other_prefs[:3]
            # Rimuovi duplicati
            suggestions = list(set(mixed_suggestions))[:6]
        else:
            suggestions = common_interests[:6]
        
        # Mostra le suggerimenti in una griglia
        cols = st.columns(2)
        for idx, place in enumerate(suggestions):
            with cols[idx % 2]:
                with st.container():
                    st.markdown(f"**{place}**")
                    # Aggiungi icona in base al tipo di luogo
                    if any(word in place.lower() for word in ["biblioteca", "museo", "libreria"]):
                        st.caption("🎨 Culturale/Intellettuale")
                    elif any(word in place.lower() for word in ["caffè", "aperitivo", "social"]):
                        st.caption("☕ Sociale/Informale")
                    elif any(word in place.lower() for word in ["corso", "workshop", "seminario"]):
                        st.caption("📚 Apprendimento")
                    elif any(word in place.lower() for word in ["parco", "escursione", "naturale"]):
                        st.caption("🌿 Natura/Relax")
        
        # Suggerimento finale
        st.markdown("---")
        st.success("""
        💡 **Consiglio:** Gli ambienti migliori per conoscersi sono quelli che permettono conversazioni 
        autentiche. Scegliete luoghi dove entrambi vi sentite a vostro agio per essere voi stessi.
        """)
    
    st.divider()
    
    # PRINCIPI GENERALI PER RELAZIONI SANE
    st.subheader("💖 Principi per relazioni sane")
    
    with st.container():
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🎯 **Comunicazione Efficace**")
            st.markdown("""
            • Ascolta attivamente senza interrompere
            • Esprimi bisogni in modo chiaro e rispettoso
            • Usa messaggi in prima persona ("Io sento...")
            • Chiedi chiarimenti invece di supporre
            • Riconosci e valida le emozioni dell'altro
            """)
        
        with col2:
            st.markdown("#### 🎯 **Gestione dei Conflitti**")
            st.markdown("""
            • Affronta i problemi quando sei calmo
            • Concentrati sul problema, non sulla persona
            • Cerca soluzioni win-win
            • Impara a scendere a compromessi
            • Perdona e lascia andare il risentimento
            """)
        
        st.markdown("---")
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.markdown("#### 🎯 **Crescita Individuale e di Coppia**")
            st.markdown("""
            • Mantieni la tua individualità e interessi
            • Sostieni i sogni e le aspirazioni del partner
            • Imparate insieme nuove cose
            • Create tradizioni e rituali di coppia
            • Festeggiate i successi insieme
            """)
        
        with col4:
            st.markdown("#### 🎯 **Intimità e Connessione**")
            st.markdown("""
            • Dedicate tempo di qualità regolarmente
            • Siate vulnerabili e autentici
            • Mantenete l'intimità fisica ed emotiva
            • Create ricordi insieme
            • Esprimete gratitudine e apprezzamento
            """)
    
    st.divider()
    
    # DISCLAIMER FINALE
    with st.container():
        st.warning("""
        ## ⚠️ Importante ricordare
        
        **Questa guida è basata su:**
        - Teorie popolari sulle relazioni e personalità
        - Generalizzazioni statistiche (non sempre applicabili)
        - Interpretazioni divulgative del MBTI
        - Modello Assertivo/Turbolento di 16Personalities.com
        
        **Cosa non è:**
        - Consiglio psicologico professionale
        - Garanzia di successo relazionale
        - Sostituto dell'esperienza personale
        - Basato su ricerca scientifica
        
        **Il miglior approccio:**
        - Osserva la persona reale (non solo il tipo)
        - Adatta il tuo comportamento alla situazione specifica
        - Comunica apertamente e onestamente
        - Sii flessibile e aperto all'apprendimento
        - Ricorda che ogni relazione è unica
        """)
    
    # Pulsanti finali
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Nuova esplorazione", use_container_width=True):
            reset_test()
    
    with col2:
        if st.button("📊 Torna al profilo", use_container_width=True):
            st.session_state.test_phase = "results"
            st.rerun()

# Footer
st.divider()
st.caption("""
MBTI Explorer | Strumento per l'autoconoscenza e le relazioni | 
Basato su interpretazioni popolari del modello MBTI | 
Non affiliato con Myers-Briggs Foundation o enti ufficiali MBTI® | 
Privacy: nessun dato personale viene salvato o trasmesso
""")