# app.py - MBTI EXPLORER - Final Version with Relationship Guide
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import random

# ========== CONFIGURATION ==========
st.set_page_config(
    page_title="MBTI Explorer | Self-Knowledge Tool",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for smaller font in metrics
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

# ========== GLOBAL DEFINITIONS ==========
MBTI_OPTIONS = [
    'INTJ', 'INTP', 'ENTJ', 'ENTP',
    'INFJ', 'INFP', 'ENFJ', 'ENFP',
    'ISTJ', 'ISFJ', 'ESTJ', 'ESFJ',
    'ISTP', 'ISFP', 'ESTP', 'ESFP'
]

VARIANT_OPTIONS = ["Assertive", "Turbulent"]

# ========== FUNCTIONS ==========
def get_personality_name(mbti_type):
    """Popular names from 16Personalities.com (unofficial)"""
    names = {
        'INTJ': "Architect", 'INTP': "Logician", 'ENTJ': "Commander", 'ENTP': "Debater",
        'INFJ': "Advocate", 'INFP': "Mediator", 'ENFJ': "Protagonist", 'ENFP': "Campaigner",
        'ISTJ': "Logistician", 'ISFJ': "Defender", 'ESTJ': "Executive", 'ESFJ': "Consul",
        'ISTP': "Virtuoso", 'ISFP': "Adventurer", 'ESTP': "Entrepreneur", 'ESFP': "Entertainer"
    }
    return names.get(mbti_type, mbti_type)

def get_personality_description(mbti_type):
    """Descriptions based on popular interpretations - WITH DISCLAIMER"""
    descriptions = {
        'INTJ': {
            "name": "Architect (INTJ)",
            "description": "INTJs are often described as strategic thinkers with analytical minds and strong determination.",
            "strengths": ["Strategic thinking", "Analytical ability", "Determination", "Independence"],
            "challenges": ["Possible excessive criticism", "Difficulty with emotional expression", "Perfectionism"],
            "communication_tips": "Speak directly and logically, provide concrete data",
            "typical_careers": "Research, engineering, strategic planning",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'INTP': {
            "name": "Logician (INTP)",
            "description": "INTPs are often portrayed as philosophers and inventors with curious minds seeking to understand fundamental principles.",
            "strengths": ["Logical creativity", "Mental flexibility", "Love for knowledge"],
            "challenges": ["Procrastination", "Difficulty with routines", "Practical details"],
            "communication_tips": "Be open to theoretical discussions, avoid emotional pressure",
            "typical_careers": "Research, software development, analysis",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'INFJ': {
            "name": "Advocate (INFJ)",
            "description": "INFJs are often described as reserved yet charismatic idealists, guided by deep values.",
            "strengths": ["Empathy", "Creative vision", "Determination"],
            "challenges": ["Perfectionism", "Sensitivity to criticism", "Overload"],
            "communication_tips": "Show authenticity, talk about values and meanings",
            "typical_careers": "Counseling, writing, teaching",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'INFP': {
            "name": "Mediator (INFP)",
            "description": "INFPs are often portrayed as poetic idealists guided by their own values.",
            "strengths": ["Empathy", "Creativity", "Authenticity"],
            "challenges": ["Excessive sensitivity", "Difficulty with conflicts", "Self-criticism"],
            "communication_tips": "Be kind and authentic, avoid direct criticism",
            "typical_careers": "Art, writing, psychology",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ISTJ': {
            "name": "Logistician (ISTJ)",
            "description": "ISTJs are often presented as practical and responsible individuals who value tradition and reliability.",
            "strengths": ["Reliability", "Organization", "Responsibility"],
            "challenges": ["Possible rigidity", "Resistance to change"],
            "communication_tips": "Be punctual and precise, keep promises",
            "typical_careers": "Administration, accounting, management",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ISFJ': {
            "name": "Defender (ISFJ)",
            "description": "ISFJs are often described as dedicated and caring protectors.",
            "strengths": ["Loyalty", "Practicality", "Sensitivity"],
            "challenges": ["Difficulty saying no", "Possible resistance to change"],
            "communication_tips": "Show appreciation, be respectful",
            "typical_careers": "Healthcare, teaching, social services",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ISTP': {
            "name": "Virtuoso (ISTP)",
            "description": "ISTPs are often portrayed as pragmatic and skilled at solving practical problems.",
            "strengths": ["Practicality", "Calm under pressure", "Technical competence"],
            "challenges": ["Impulsiveness", "Difficulty with long-term commitments"],
            "communication_tips": "Be direct, focus on practical solutions",
            "typical_careers": "Technical fields, mechanics, emergency services",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ISFP': {
            "name": "Adventurer (ISFP)",
            "description": "ISFPs are often described as flexible artists sensitive to experiences.",
            "strengths": ["Creativity", "Sensitivity", "Adaptability"],
            "challenges": ["Shyness", "Conflict avoidance"],
            "communication_tips": "Be authentic, appreciate their artistic sensitivity",
            "typical_careers": "Art, design, music",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ESTP': {
            "name": "Entrepreneur (ESTP)",
            "description": "ESTPs are often presented as energetic and action-oriented.",
            "strengths": ["Energy", "Persuasion", "Adaptability"],
            "challenges": ["Impulsiveness", "Impatience"],
            "communication_tips": "Be dynamic, focus on the present",
            "typical_careers": "Sales, entrepreneurship, sports",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ESFP': {
            "name": "Entertainer (ESFP)",
            "description": "ESFPs are often portrayed as spontaneous and enthusiastic about social life.",
            "strengths": ["Energy", "Charisma", "Optimism"],
            "challenges": ["Possible disorganization", "Sensitivity to criticism"],
            "communication_tips": "Be lively and positive, appreciate their enthusiasm",
            "typical_careers": "Entertainment, events, public relations",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ENFP': {
            "name": "Campaigner (ENFP)",
            "description": "ENFPs are often described as enthusiastic and creative, always seeking new possibilities.",
            "strengths": ["Creativity", "Energy", "Empathy"],
            "challenges": ["Disorganization", "Sensitivity to rejection"],
            "communication_tips": "Be open to new ideas, appreciate their creativity",
            "typical_careers": "Counseling, creativity, communication",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ENTP': {
            "name": "Debater (ENTP)",
            "description": "ENTPs are often portrayed as intelligent inventors who love intellectual challenges.",
            "strengths": ["Creativity", "Intelligence", "Curiosity"],
            "challenges": ["Possible insensitivity", "Impatience"],
            "communication_tips": "Challenge them intellectually, be open to debate",
            "typical_careers": "Entrepreneurship, innovation, consulting",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ESTJ': {
            "name": "Executive (ESTJ)",
            "description": "ESTJs are often presented as effective organizers who manage competently.",
            "strengths": ["Organization", "Loyalty", "Determination"],
            "challenges": ["Possible rigidity", "Insensitivity"],
            "communication_tips": "Be direct and organized, respect structures",
            "typical_careers": "Management, administration, organization",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ESFJ': {
            "name": "Consul (ESFJ)",
            "description": "ESFJs are often described as sociable and caring, attentive to others' needs.",
            "strengths": ["Sociability", "Reliability", "Empathy"],
            "challenges": ["Sensitivity to conflict", "Need for approval"],
            "communication_tips": "Be warm and respectful, appreciate their support",
            "typical_careers": "Teaching, assistance, human resources",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ENFJ': {
            "name": "Protagonist (ENFJ)",
            "description": "ENFJs are often portrayed as charismatic and inspiring leaders.",
            "strengths": ["Charisma", "Empathy", "Persuasion"],
            "challenges": ["Sensitivity to criticism", "Perfectionism"],
            "communication_tips": "Be authentic, talk about values and growth",
            "typical_careers": "Leadership, teaching, coaching",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        },
        'ENTJ': {
            "name": "Commander (ENTJ)",
            "description": "ENTJs are often described as determined and strategically skilled leaders.",
            "strengths": ["Leadership", "Determination", "Efficiency"],
            "challenges": ["Stubbornness", "Possible insensitivity"],
            "communication_tips": "Be direct and competent, present concrete facts",
            "typical_careers": "Corporate leadership, consulting, planning",
            "source_note": "Names and descriptions inspired by 16Personalities.com"
        }
    }
    return descriptions.get(mbti_type, {
        "name": f"{mbti_type}",
        "description": "Unique personality with distinctive characteristics.",
        "strengths": ["Adaptability", "Creativity", "Determination"],
        "challenges": ["No specific challenges identified"],
        "communication_tips": "Open and respectful communication",
        "typical_careers": "Various professional possibilities",
        "source_note": "Generic description"
    })

def calculate_mbti():
    """Calculate MBTI type from scores"""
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
        variant = "Assertive" if confidence_score >= 1.5 else "Turbulent"
    else:
        variant = "Assertive"
    
    return mbti_type, variant

def record_answer(score):
    """Record the answer"""
    statement = statements[st.session_state.current_question]
    st.session_state.answers[statement['id']] = score
    
    trait_pair = statement['trait'].split("/")
    positive_trait = trait_pair[0] if statement['positive'] == trait_pair[0] else trait_pair[1]
    negative_trait = trait_pair[1] if positive_trait == trait_pair[0] else trait_pair[0]
    
    if score > 0:
        st.session_state.trait_scores[positive_trait] += abs(score)
    elif score < 0:
        st.session_state.trait_scores[negative_trait] += abs(score)
    
    if st.session_state.current_question < len(statements) - 1:
        st.session_state.current_question += 1
        st.rerun()
    else:
        st.session_state.mbti_result = calculate_mbti()
        st.session_state.test_phase = "results"
        st.rerun()

def reset_test():
    """Reset the test but keep direct selection options"""
    # Save direct selections if present
    pre_selected_mbti = st.session_state.get("pre_selected_mbti", "--- Select ---")
    pre_selected_variant = st.session_state.get("pre_selected_variant", "--- Select ---")
    
    # Clear all state
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    
    # Restore direct selections
    if pre_selected_mbti != "--- Select ---":
        st.session_state.pre_selected_mbti = pre_selected_mbti
    if pre_selected_variant != "--- Select ---":
        st.session_state.pre_selected_variant = pre_selected_variant
    
    # Re-initialize base state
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
    """Go to relationship guide"""
    st.session_state.test_phase = "relationships"
    st.rerun()

def get_relationship_tips(your_type, other_type):
    """Relationship tips based on popular theories"""
    tips = {
        'E': ["Organize social activities", "Share experiences"],
        'I': ["Respect alone time", "Create intimate moments"],
        'S': ["Appreciate practical details", "Be concrete"],
        'N': ["Explore ideas together", "Talk about possibilities"],
        'T': ["Be logical in discussions", "Appreciate competence"],
        'F': ["Show empathy", "Value harmony"],
        'J': ["Respect plans", "Be reliable"],
        'P': ["Be flexible", "Appreciate spontaneity"]
    }
    
    your_tips = [tips[letter] for letter in your_type]
    other_tips = [tips[letter] for letter in other_type]
    
    return {
        "you": your_tips,
        "other": other_tips,
        "advice": f"As {your_type}, you might appreciate: {', '.join([t[0] for t in your_tips])}. With {other_type}, remember they might appreciate: {', '.join([t[0] for t in other_tips])}."
    }

# ========== INITIALIZATION ==========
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

# ========== STATEMENTS ==========
statements = [
    {"id": 1, "text": "I recharge by being with other people", "trait": "E/I", "positive": "E"},
    {"id": 2, "text": "After an intense day, I prefer to be alone", "trait": "E/I", "positive": "I"},
    {"id": 3, "text": "I find it easy to converse with strangers", "trait": "E/I", "positive": "E"},
    {"id": 4, "text": "I feel comfortable being the center of attention", "trait": "E/I", "positive": "E"},
    {"id": 5, "text": "I prefer parties with many people", "trait": "E/I", "positive": "E"},
    {"id": 6, "text": "I need alone time to recharge", "trait": "E/I", "positive": "I"},
    {"id": 7, "text": "I willingly talk about my feelings", "trait": "E/I", "positive": "E"},
    {"id": 8, "text": "I feel more myself when I'm alone", "trait": "E/I", "positive": "I"},
    {"id": 9, "text": "I get bored when I'm alone for too long", "trait": "E/I", "positive": "E"},
    {"id": 10, "text": "I prefer listening to talking", "trait": "E/I", "positive": "I"},
    {"id": 11, "text": "I like being surrounded by people", "trait": "E/I", "positive": "E"},
    {"id": 12, "text": "I reflect before expressing opinions", "trait": "E/I", "positive": "I"},
    {"id": 13, "text": "I find crowded environments stimulating", "trait": "E/I", "positive": "E"},
    {"id": 14, "text": "I feel overwhelmed by too many interactions", "trait": "E/I", "positive": "I"},
    {"id": 15, "text": "Sharing experiences makes me happy", "trait": "E/I", "positive": "E"},
    {"id": 16, "text": "I rely more on concrete facts than abstract theories", "trait": "S/N", "positive": "S"},
    {"id": 17, "text": "I like imagining scenarios and future possibilities", "trait": "S/N", "positive": "N"},
    {"id": 18, "text": "I notice practical details that others might overlook", "trait": "S/N", "positive": "S"},
    {"id": 19, "text": "I often trust my intuition when making decisions", "trait": "S/N", "positive": "N"},
    {"id": 20, "text": "I focus on what's happening here and now", "trait": "S/N", "positive": "S"},
    {"id": 21, "text": "I'm fascinated by innovative and visionary ideas", "trait": "S/N", "positive": "N"},
    {"id": 22, "text": "I prefer following proven and safe procedures", "trait": "S/N", "positive": "S"},
    {"id": 23, "text": "I often look for hidden or symbolic meanings in situations", "trait": "S/N", "positive": "N"},
    {"id": 24, "text": "I appreciate practical and immediate solutions", "trait": "S/N", "positive": "S"},
    {"id": 25, "text": "I'm interested in complex theories and abstract concepts", "trait": "S/N", "positive": "N"},
    {"id": 26, "text": "I trust my direct experience more than hypotheses", "trait": "S/N", "positive": "S"},
    {"id": 27, "text": "I see the big picture first and then focus on details", "trait": "S/N", "positive": "N"},
    {"id": 28, "text": "I prefer having concrete and tangible results", "trait": "S/N", "positive": "S"},
    {"id": 29, "text": "I enjoy imagining and speculating about how the future could be", "trait": "S/N", "positive": "N"},
    {"id": 30, "text": "I'm good at remembering specific facts and precise data", "trait": "S/N", "positive": "S"},
    {"id": 31, "text": "I make decisions based on logic", "trait": "T/F", "positive": "T"},
    {"id": 32, "text": "I consider others' feelings", "trait": "T/F", "positive": "F"},
    {"id": 33, "text": "Truth is more important than kindness", "trait": "T/F", "positive": "T"},
    {"id": 34, "text": "I maintain harmony in relationships", "trait": "T/F", "positive": "F"},
    {"id": 35, "text": "I analyze situations rationally", "trait": "T/F", "positive": "T"},
    {"id": 36, "text": "I'm sensitive to moods", "trait": "T/F", "positive": "F"},
    {"id": 37, "text": "Logical consistency is important", "trait": "T/F", "positive": "T"},
    {"id": 38, "text": "I feel uncomfortable criticizing", "trait": "T/F", "positive": "F"},
    {"id": 39, "text": "I evaluate people based on skills", "trait": "T/F", "positive": "T"},
    {"id": 40, "text": "I appreciate empathy", "trait": "T/F", "positive": "F"},
    {"id": 41, "text": "Decisions based on facts, not emotions", "trait": "T/F", "positive": "T"},
    {"id": 42, "text": "I empathize with emotional situations", "trait": "T/F", "positive": "F"},
    {"id": 43, "text": "I prefer constructive criticism", "trait": "T/F", "positive": "T"},
    {"id": 44, "text": "I avoid conflicts that hurt feelings", "trait": "T/F", "positive": "F"},
    {"id": 45, "text": "Objectivity is fundamental", "trait": "T/F", "positive": "T"},
    {"id": 46, "text": "I plan my activities in advance", "trait": "J/P", "positive": "J"},
    {"id": 47, "text": "I prefer keeping my options open", "trait": "J/P", "positive": "P"},
    {"id": 48, "text": "I feel comfortable with deadlines and defined schedules", "trait": "J/P", "positive": "J"},
    {"id": 49, "text": "I appreciate being able to change plans at the last minute", "trait": "J/P", "positive": "P"},
    {"id": 50, "text": "I like making to-do lists", "trait": "J/P", "positive": "J"},
    {"id": 51, "text": "I find it stimulating when something unexpected happens", "trait": "J/P", "positive": "P"},
    {"id": 52, "text": "I complete one project before starting another", "trait": "J/P", "positive": "J"},
    {"id": 53, "text": "I often work on multiple things simultaneously", "trait": "J/P", "positive": "P"},
    {"id": 54, "text": "I feel satisfied when I complete my plans", "trait": "J/P", "positive": "J"},
    {"id": 55, "text": "I appreciate being able to improvise and adapt in the moment", "trait": "J/P", "positive": "P"},
    {"id": 56, "text": "I prefer clarity and definition in my commitments", "trait": "J/P", "positive": "J"},
    {"id": 57, "text": "I easily get bored with routines that are too rigid", "trait": "J/P", "positive": "P"},
    {"id": 58, "text": "I organize my things in an orderly and systematic way", "trait": "J/P", "positive": "J"},
    {"id": 59, "text": "I find that a bit of disorder can stimulate creativity", "trait": "J/P", "positive": "P"},
    {"id": 60, "text": "It stresses me not to have a defined plan", "trait": "J/P", "positive": "J"}
]

if 'statements_shuffled' not in st.session_state:
    random.shuffle(statements)
    st.session_state.statements_shuffled = statements
else:
    statements = st.session_state.statements_shuffled

# ========== INTERFACE - WELCOME PAGE ==========
if st.session_state.test_phase == "welcome":
    st.title("🧠 MBTI Explorer")
    st.markdown("### A tool for self-knowledge and relationships")
    
    st.divider()
    
    # IMPORTANT DISCLAIMER
    with st.container():
        st.warning("""
        ## ⚠️ IMPORTANT - READ BEFORE PROCEEDING
        
        This tool is based on the **popular MBTI model**, not the official version.
        
        **What you need to know:**
        
        1. **It is not a scientific tool** - It's for personal exploration
        2. **The official MBTI** does not provide compatibility indicators
        3. **The descriptions** are popular interpretations, not psychological profiles
        4. **The "compatibilities"** are speculative theories without scientific basis
        
        **Sources of inspiration:**
        - Type names from 16Personalities.com (not affiliated with official MBTI)
        - Communication theories between personality types
        - Popular literature on personality psychology
        
        **Not affiliated with:** Myers-Briggs Foundation, CAPT, or any official MBTI® entity
        """)
    
    st.divider()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("🚀 Start Exploration", type="primary", use_container_width=True):
            st.session_state.test_phase = "test"
            st.rerun()
    
    st.divider()
    
    # Option to skip directly
    st.subheader("⏭️ Already know your MBTI type?")
    
    col_a, col_b, col_c = st.columns([2, 1, 2])
    
    with col_a:
        selected_mbti = st.selectbox(
            "Select your MBTI type:",
            ["--- Select ---"] + MBTI_OPTIONS,
            key="pre_selected_mbti"
        )
    
    with col_b:
        selected_variant = st.selectbox(
            "Variant:",
            ["--- Select ---"] + VARIANT_OPTIONS,
            key="pre_selected_variant"
        )
    
    with col_c:
        st.write("")  # Empty space
        st.write("")  # Empty space
        if st.button("🎯 Go to Your Analysis", 
                    use_container_width=True,
                    disabled=selected_mbti == "--- Select ---" or selected_variant == "--- Select ---"):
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
    
    # Additional information
    with st.expander("📚 Learn more about MBTI"):
        st.write("""
        **What is MBTI (Myers-Briggs Type Indicator)?**
        
        The MBTI® is a self-assessment tool developed by Isabel Briggs Myers 
        and Katharine Cook Briggs, based on Carl Jung's theories.
        
        **The 4 dichotomies:**
        1. **Energy**: Extraversion (E) vs Introversion (I)
        2. **Perception**: Sensing (S) vs Intuition (N)
        3. **Decision**: Thinking (T) vs Feeling (F)
        4. **Lifestyle**: Judging (J) vs Perceiving (P)
        
        **Important limitations:**
        - Does not measure abilities or intelligence
        - Not a clinical psychological test
        - Types are not "better" or "worse"
        - People can change over time
        
        **For professional use** of MBTI, look for a certified practitioner.
        """)

# ========== INTERFACE - PART 1: TEST ==========
elif st.session_state.test_phase == "test":
    st.title("🧠 Explore Your MBTI Profile")
    st.write("**60 statements • 5-point Likert scale • For self-knowledge**")
    
    st.divider()
    
    progress = (st.session_state.current_question + 1) / len(statements)
    st.write(f"**Question {st.session_state.current_question + 1} of {len(statements)}**")
    st.progress(progress)
    
    statement = statements[st.session_state.current_question]
    
    with st.container():
        st.markdown("---")
        st.subheader(f"Statement {st.session_state.current_question + 1}")
        st.markdown(f"### **{statement['text']}**")
        st.markdown("**How much do you agree with this statement?**")
        st.markdown("---")
    
    st.write("**Select your answer:**")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.button("😠\nNot at all", key=f"p1_{statement['id']}", use_container_width=True):
            record_answer(-2)
    
    with col2:
        if st.button("🙁\nA little", key=f"p2_{statement['id']}", use_container_width=True):
            record_answer(-1)
    
    with col3:
        if st.button("😐\nNeutral", key=f"p3_{statement['id']}", use_container_width=True):
            record_answer(0)
    
    with col4:
        if st.button("🙂\nSomewhat", key=f"p4_{statement['id']}", use_container_width=True):
            record_answer(1)
    
    with col5:
        if st.button("😄\nCompletely", key=f"p5_{statement['id']}", use_container_width=True):
            record_answer(2)
    
    st.divider()
    nav_col1, nav_col2, nav_col3 = st.columns([1, 2, 1])
    
    with nav_col1:
        if st.session_state.current_question > 0:
            if st.button("← Back", key="back", use_container_width=True):
                st.session_state.current_question -= 1
                st.rerun()
    
    with nav_col2:
        st.write(f"Progress: {int(progress*100)}%")
    
    with nav_col3:
        if st.button("Skip →", key="skip", use_container_width=True):
            if st.session_state.current_question < len(statements) - 1:
                st.session_state.current_question += 1
                st.rerun()

# PART 2: RESULTS WITH DETAILED DESCRIPTIONS
elif st.session_state.test_phase == "results":
    if st.session_state.mbti_result is None:
        st.session_state.mbti_result = calculate_mbti()
    
    mbti_type, variant = st.session_state.mbti_result
    description = get_personality_description(mbti_type)
    
    st.title("🎉 Exploration Completed!")
    st.divider()
    
    with st.container():
        st.markdown(f"## Your profile according to popular interpretations:")
        st.markdown(f"# **{mbti_type}**")
        st.markdown(f"### *{description['name']}*")
        
        if variant == "Assertive":
            st.info(f"**Variant: {variant}** - According to 16Personalities.com")
        else:
            st.info(f"**Variant: {variant}** - According to 16Personalities.com")
        
        st.caption(f"*{description['source_note']}*")
    
    st.divider()
    
    # PREFERENCES SECTION WITH COMPLETE TEXT AND SMALLER FONT
    st.subheader("📊 Your Preferences (based on responses)")
    
    # Function to get full description
    def get_full_description(letter, score):
        descriptions = {
            'E': ('Energy', 'Extraversion'),
            'I': ('Energy', 'Introversion'),
            'S': ('Perception', 'Sensing'),
            'N': ('Perception', 'Intuition'),
            'T': ('Decision', 'Thinking'),
            'F': ('Decision', 'Feeling'),
            'J': ('Organization', 'Judging'),
            'P': ('Organization', 'Perceiving')
        }
        return descriptions.get(letter, (letter, ''))
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        ei_score = st.session_state.trait_scores['E'] - st.session_state.trait_scores['I']
        pref = 'Extraversion' if ei_score > 0 else 'Introversion'
        full_name, desc = get_full_description('E' if ei_score > 0 else 'I', ei_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, desc, f"{abs(ei_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        sn_score = st.session_state.trait_scores['S'] - st.session_state.trait_scores['N']
        pref = 'Sensing' if sn_score > 0 else 'Intuition'
        full_name, desc = get_full_description('S' if sn_score > 0 else 'N', sn_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, desc, f"{abs(sn_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        tf_score = st.session_state.trait_scores['T'] - st.session_state.trait_scores['F']
        pref = 'Thinking' if tf_score > 0 else 'Feeling'
        full_name, desc = get_full_description('T' if tf_score > 0 else 'F', tf_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, desc, f"{abs(tf_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        jp_score = st.session_state.trait_scores['J'] - st.session_state.trait_scores['P']
        pref = 'Judging' if jp_score > 0 else 'Perceiving'
        full_name, desc = get_full_description('J' if jp_score > 0 else 'P', jp_score)
        with st.container():
            st.markdown(f"<div class='small-metric'>", unsafe_allow_html=True)
            st.metric(full_name, desc, f"{abs(jp_score)}")
            st.markdown("</div>", unsafe_allow_html=True)
    
    st.divider()
    
    # DETAILED DESCRIPTION
    st.subheader("📖 Popular Description")
    
    with st.container():
        st.markdown(f"**{description['description']}**")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### ✅ **Commonly Cited Strengths**")
            for point in description['strengths']:
                st.markdown(f"• {point}")
        
        with col2:
            st.markdown("#### ⚠️ **Potential Challenges Mentioned**")
            for challenge in description['challenges']:
                st.markdown(f"• {challenge}")
        
        st.markdown("---")
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.markdown("#### 💼 **Commonly Associated Careers**")
            st.write(description['typical_careers'])
        
        with col4:
            st.markdown("#### 🗣️ **Preferred Communication**")
            st.write(description['communication_tips'])
    
    st.divider()
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Retake Exploration", use_container_width=True):
            reset_test()
    
    with col2:
        if st.button("💞 Relationship Guide", type="primary", use_container_width=True):
            go_to_relationships_guide()
    
    with col3:
        report = f"""MBTI EXPLORER - RESULTS
Type: {mbti_type}
Popular name: {description['name']}
Variant: {variant}
Description: {description['description']}
Strengths: {', '.join(description['strengths'])}
Challenges: {', '.join(description['challenges'])}
Preferred communication: {description['communication_tips']}
Associated careers: {description['typical_careers']}
Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}

NOTE: This is a profile based on popular interpretations,
not professional psychological analysis.
"""
        st.download_button(
            label="📥 Download Profile",
            data=report,
            file_name=f"mbti_profile_{mbti_type}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    st.divider()
    
    # Option to edit profile
    with st.expander("✏️ Edit Your Profile"):
        st.write("If you want to explore a different profile:")
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            new_mbti = st.selectbox(
                "New MBTI type:",
                MBTI_OPTIONS,
                index=MBTI_OPTIONS.index(mbti_type) if mbti_type in MBTI_OPTIONS else 0,
                key="edit_mbti"
            )
        
        with col_b:
            new_variant = st.selectbox(
                "New variant:",
                VARIANT_OPTIONS,
                index=VARIANT_OPTIONS.index(variant) if variant in VARIANT_OPTIONS else 0,
                key="edit_variant"
            )
        
        if st.button("💾 Apply Changes", type="secondary"):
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

# PART 3: RELATIONSHIP GUIDE
elif st.session_state.test_phase == "relationships":
    mbti_type, variant = st.session_state.mbti_result
    
    st.title("💞 Relationship Guide")
    st.write(f"Explore relational dynamics with different personality types")
    st.caption(f"**Your profile: {mbti_type} ({get_personality_name(mbti_type)}) - {variant}**")
    
    # INLINE NAVIGATION BUTTONS
    col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
    
    with col_nav1:
        if st.button("← Back to Profile", use_container_width=True):
            st.session_state.test_phase = "results"
            st.rerun()
    
    with col_nav3:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state.test_phase = "welcome"
            st.rerun()
    
    st.divider()
    
    # SECTION: COMPLEMENTARY PERSONALITIES
    st.subheader("🤝 Types Often Considered Complementary")
    
    # Complementarity matrix based on popular theories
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
    
    complementaries = complementary_matrix.get(mbti_type, [])
    
    if complementaries:
        cols = st.columns(len(complementaries))
        for idx, comp_type in enumerate(complementaries):
            with cols[idx]:
                with st.container():
                    st.markdown(f"### {comp_type}")
                    st.markdown(f"**{get_personality_name(comp_type)}**")
    else:
        st.write("No specific complementarity in popular theories")
    
    st.info("""
    **Note:** These complementarities are based on non-scientific theories.
    According to some interpretations, types with complementary cognitive functions 
    might balance each other (e.g., INTP with ENTJ, INFJ with ENFP).
    """)
    
    st.divider()
    
    # SECTION: ASSERTIVE/TURBULENT DYNAMICS
    st.subheader("⚖️ Assertive/Turbulent Dynamics in Relationships")
    
    with st.container():
        col_a, col_b, col_c = st.columns(3)
        
        with col_a:
            with st.container():
                st.markdown("### 🦁 Assertive + Assertive")
                st.markdown("""
                **Characteristics:**
                • High emotional stability
                • Lower sensitivity to stress
                • Direct communication
                • Potential stagnation
                
                **Challenges:**
                • Less emotional growth
                • Possible lack of depth
                """)
        
        with col_b:
            with st.container():
                st.markdown("### 🌊 Turbulent + Turbulent")
                st.markdown("""
                **Characteristics:**
                • High emotional intensity
                • Great depth
                • Mutual personal growth
                • Shared sensitivity
                
                **Challenges:**
                • Potential instability
                • Frequent emotional conflicts
                """)
        
        with col_c:
            with st.container():
                st.markdown("### ⚡ Assertive + Turbulent")
                st.markdown("""
                **Characteristics:**
                • Natural balance
                • Emotional complementarity
                • Mutual stabilization
                • Mutual enrichment
                
                **Advantages:**
                • Most common in couples
                • Maximum growth potential
                """)
    
    st.warning("""
    **Important disclaimer:** These dynamics are based on the 16Personalities.com model
    and not on scientific research. Every relationship is unique and depends on many factors
    beyond personality.
    """)
    
    st.divider()
    
    # SELECTING A TYPE TO ANALYZE
    st.subheader("🎯 Explore Dynamics with a Specific Type")
    
    selected_other_type = st.selectbox(
        "Choose an MBTI type:",
        ["--- Select ---"] + MBTI_OPTIONS,
        key="selected_other_type"
    )
    
    if selected_other_type != "--- Select ---":
        tips = get_relationship_tips(mbti_type, selected_other_type)
        
        st.divider()
        
        col1, col2 = st.columns(2)
        
        with col1:
            with st.container():
                st.markdown(f"### Your profile: **{mbti_type}**")
                st.markdown(f"*{get_personality_name(mbti_type)}*")
                st.markdown("**In the relationship you might appreciate:**")
                for tip in tips["you"]:
                    st.markdown(f"• {tip[0]}")
        
        with col2:
            with st.container():
                st.markdown(f"### Selected profile: **{selected_other_type}**")
                st.markdown(f"*{get_personality_name(selected_other_type)}*")
                st.markdown("**In the relationship they might appreciate:**")
                for tip in tips["other"]:
                    st.markdown(f"• {tip[0]}")
        
        # SPECIFIC ASSERTIVE/TURBULENT DYNAMIC
        st.divider()
        st.subheader(f"⚖️ {variant} + ? Dynamics")
        
        # Ask user to select the other person's variant
        st.markdown("**Select the other person's variant:**")
        other_variant = st.radio(
            f"The person with type {selected_other_type} is:",
            ["Assertive", "Turbulent"],
            horizontal=True,
            key="other_variant_select"
        )
        
        # Dynamics definitions
        dynamics_info = {
            ("Assertive", "Assertive"): {
                "title": "🦁 Double Assertiveness",
                "description": "Both self-confident and emotionally stable. Relationship with high stability but watch out for routine.",
                "strengths": [
                    "High emotional stability",
                    "Lower sensitivity to stress", 
                    "Direct and clear communication",
                    "Quick and confident decisions"
                ],
                "challenges": [
                    "Possible lack of emotional depth",
                    "Risk of stagnation in the relationship",
                    "Less exploration of complex emotions"
                ],
                "advice": [
                    "Regularly schedule moments of deep sharing",
                    "Explore new interests and hobbies together",
                    "Create rituals that break the routine",
                    "Make space for mutual vulnerability"
                ]
            },
            ("Assertive", "Turbulent"): {
                "title": "⚡ Perfect Complementarity",
                "description": "Natural balance between stability and depth. The Assertive brings security, the Turbulent brings emotional intensity.",
                "strengths": [
                    "Perfect balance between stability and depth",
                    "Continuous mutual personal growth",
                    "Natural emotional complementarity",
                    "Balanced support in every situation"
                ],
                "challenges": [
                    "Differences in approaching stress and criticism",
                    "Communication requiring adaptation",
                    "Different emotional processing rhythms"
                ],
                "advice": [
                    "Assertive: be patient with your partner's sensitivity",
                    "Turbulent: appreciate the stability you receive",
                    "Create separate spaces for both styles",
                    "Define conflict management strategies together"
                ]
            },
            ("Turbulent", "Turbulent"): {
                "title": "🌊 Double Intensity",
                "description": "Emotionally rich and deeply connected relationship. High personal growth but also high intensity.",
                "strengths": [
                    "Deep mutual emotional understanding",
                    "High motivation for personal improvement",
                    "Shared intensity and passion",
                    "Very sensitive emotional support"
                ],
                "challenges": [
                    "Potential instability in stressful situations",
                    "More frequent and intense emotional conflicts",
                    "Risk of mutual emotional overload"
                ],
                "advice": [
                    "Create stabilizing routines and rituals",
                    "Learn conflict management techniques",
                    "Regularly celebrate successes and small victories",
                    "Define 'emotional break' spaces when needed"
                ]
            }
        }
        
        # Determine the correct key (handles both A-T and T-A as complementarity)
        if variant == "Assertive" and other_variant == "Turbulent":
            dynamic_key = ("Assertive", "Turbulent")
        elif variant == "Turbulent" and other_variant == "Assertive":
            dynamic_key = ("Assertive", "Turbulent")  # Same dynamic
        else:
            dynamic_key = (variant, other_variant)
        
        if dynamic_key in dynamics_info:
            info = dynamics_info[dynamic_key]
            
            # Show title and description
            st.markdown(f"### {info['title']}")
            st.markdown(f"*{info['description']}*")
            
            # Show strengths and challenges in columns
            col_strength, col_challenges = st.columns(2)
            
            with col_strength:
                with st.container():
                    st.markdown("#### ✅ **Strengths**")
                    for point in info['strengths']:
                        st.markdown(f"• {point}")
            
            with col_challenges:
                with st.container():
                    st.markdown("#### ⚠️ **Challenges to Consider**")
                    for challenge in info['challenges']:
                        st.markdown(f"• {challenge}")
            
            st.divider()
            
            # Show practical advice
            st.markdown("#### 🎯 **Practical Advice for the Couple**")
            for advice_item in info['advice']:
                st.markdown(f"• {advice_item}")
            
            # Add note on popular statistics
            st.divider()
            if dynamic_key == ("Assertive", "Turbulent"):
                st.info("""
                **Popular statistics:** According to 16Personalities.com, about 68% of successful 
                couples have an Assertive-Turbulent combination. This complementarity 
                is often considered the most balanced in popular theories.
                """)
        
        # ACTIVITIES AND MEETING PLACES
        st.divider()
        st.subheader("📍 Activities and Places to Get to Know Each Other Better")
        
        meeting_categories = {
            'I': ["Libraries", "Quiet cafes", "Museums", "Natural parks", "Specialty bookstores"],
            'E': ["Social events", "Interactive workshops", "Group classes", "Cultural festivals", "Aperitifs"],
            'S': ["Practical activities", "Manual/craft classes", "Local markets", "Guided excursions", "Tastings"],
            'N': ["Thematic conferences", "Philosophical discussion groups", "Contemporary art exhibitions", "Innovative seminars", "Futuristic events"],
            'T': ["Technology events", "Study/logic groups", "Intellectual competitions", "Science fairs", "Debate clubs"],
            'F': ["Volunteering activities", "Emotional support groups", "Creative/artistic classes", "Community cultural events", "Personal growth workshops"],
            'J': ["Structured organizations", "Courses with defined programs", "Groups with clear goals", "Planned events", "Professional associations"],
            'P': ["Spontaneous events", "Informal meetings", "Open gatherings", "Fluid socials", "Impromptu workshops"]
        }
        
        # Analysis of common preferences
        st.write("**Based on your personality preferences, you might appreciate:**")
        
        # MBTI type preferences
        your_prefs = []
        for letter in mbti_type:
            your_prefs.extend(meeting_categories.get(letter, []))
        
        # Other type preferences
        other_prefs = []
        for letter in selected_other_type:
            other_prefs.extend(meeting_categories.get(letter, []))
        
        # Find common interests
        common_interests = []
        for place in your_prefs:
            if place in other_prefs and place not in common_interests:
                common_interests.append(place)
        
        # If few in common, show a mixed selection
        if len(common_interests) < 3:
            # Take first 2-3 from each list
            mixed_suggestions = your_prefs[:3] + other_prefs[:3]
            # Remove duplicates
            suggestions = list(set(mixed_suggestions))[:6]
        else:
            suggestions = common_interests[:6]
        
        # Show suggestions in a grid
        cols = st.columns(2)
        for idx, place in enumerate(suggestions):
            with cols[idx % 2]:
                with st.container():
                    st.markdown(f"**{place}**")
                    # Add icon based on place type
                    if any(word in place.lower() for word in ["library", "museum", "bookstore"]):
                        st.caption("🎨 Cultural/Intellectual")
                    elif any(word in place.lower() for word in ["cafe", "aperitif", "social"]):
                        st.caption("☕ Social/Informal")
                    elif any(word in place.lower() for word in ["course", "workshop", "seminar"]):
                        st.caption("📚 Learning")
                    elif any(word in place.lower() for word in ["park", "excursion", "natural"]):
                        st.caption("🌿 Nature/Relaxation")
        
        # Final suggestion
        st.markdown("---")
        st.success("""
        💡 **Advice:** The best environments to get to know each other are those that allow 
        authentic conversations. Choose places where you both feel comfortable to be yourselves.
        """)
    
    st.divider()
    
    # GENERAL PRINCIPLES FOR HEALTHY RELATIONSHIPS
    st.subheader("💖 Principles for Healthy Relationships")
    
    with st.container():
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🎯 **Effective Communication**")
            st.markdown("""
            • Listen actively without interrupting
            • Express needs clearly and respectfully
            • Use "I" statements ("I feel...")
            • Ask for clarification instead of assuming
            • Acknowledge and validate the other's emotions
            """)
        
        with col2:
            st.markdown("#### 🎯 **Conflict Management**")
            st.markdown("""
            • Address problems when you're calm
            • Focus on the problem, not the person
            • Look for win-win solutions
            • Learn to compromise
            • Forgive and let go of resentment
            """)
        
        st.markdown("---")
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.markdown("#### 🎯 **Individual and Couple Growth**")
            st.markdown("""
            • Maintain your individuality and interests
            • Support your partner's dreams and aspirations
            • Learn new things together
            • Create couple traditions and rituals
            • Celebrate successes together
            """)
        
        with col4:
            st.markdown("#### 🎯 **Intimacy and Connection**")
            st.markdown("""
            • Dedicate quality time regularly
            • Be vulnerable and authentic
            • Maintain physical and emotional intimacy
            • Create memories together
            • Express gratitude and appreciation
            """)
    
    st.divider()
    
    # FINAL DISCLAIMER
    with st.container():
        st.warning("""
        ## ⚠️ Important to Remember
        
        **This guide is based on:**
        - Popular theories about relationships and personality
        - Statistical generalizations (not always applicable)
        - Divulgative interpretations of MBTI
        - Assertive/Turbulent model from 16Personalities.com
        
        **What it is not:**
        - Professional psychological advice
        - Guarantee of relational success
        - Substitute for personal experience
        - Based on scientific research
        
        **The best approach:**
        - Observe the real person (not just the type)
        - Adapt your behavior to the specific situation
        - Communicate openly and honestly
        - Be flexible and open to learning
        - Remember that every relationship is unique
        """)
    
    # Final buttons
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 New Exploration", use_container_width=True):
            reset_test()
    
    with col2:
        if st.button("📊 Back to Profile", use_container_width=True):
            st.session_state.test_phase = "results"
            st.rerun()

# Footer
st.divider()
st.caption("""
MBTI Explorer | Self-knowledge and relationships tool | 
Based on popular interpretations of the MBTI model | 
Not affiliated with Myers-Briggs Foundation or official MBTI® entities | 
Privacy: no personal data is saved or transmitted
""")