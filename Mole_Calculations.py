import streamlit as st
import random
import re
import math

st.set_page_config(page_title="Mole Calculations", layout="wide")

# -----------------------------
# Initialize session state
# -----------------------------
if 'current_index' not in st.session_state:
    st.session_state.current_index = 0
if 'correct_count' not in st.session_state:
    st.session_state.correct_count = 0
if 'total_attempts' not in st.session_state:
    st.session_state.total_attempts = 0
if 'last_answer' not in st.session_state:
    st.session_state.last_answer = ""
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'answer_checked' not in st.session_state:
    st.session_state.answer_checked = False

# -----------------------------
# Question Bank
# -----------------------------
def generate_question_bank():
    return [
        # Moles & Avogadro
        {"topic":"Moles & Avogadro","question":"How many particles are in 2 mol of CO2?","answer":"1.204e24 particles"},
        {"topic":"Moles & Avogadro","question":"Number of entities in 1.25 mol of NaCl?","answer":"7.53e23 entities"},
        {"topic":"Moles & Avogadro","question":"Convert 4.5 mol of electrons to number of electrons.","answer":"2.71e24 electrons"},
        {"topic":"Moles & Avogadro","question":"Convert 0.5 mol of H2O to number of molecules.","answer":"3.01e23 molecules"},
        {"topic":"Moles & Avogadro","question":"How many atoms are in 3 mol of O2?","answer":"3.61e24 atoms"},

        # Relative Mass
        {"topic":"Relative Mass","question":"Calculate Mr of H2O.","answer":"18.0 g/mol"},
        {"topic":"Relative Mass","question":"Calculate Mr of CO2.","answer":"44.0 g/mol"},
        {"topic":"Relative Mass","question":"Calculate Mr of Na2SO4.","answer":"142.0 g/mol"},
        {"topic":"Relative Mass","question":"Calculate Mr of C6H12O6.","answer":"180.0 g/mol"},
        {"topic":"Relative Mass","question":"Mr of Al2(SO4)3?","answer":"342.0 g/mol"},

        # Molar Mass
        {"topic":"Molar Mass","question":"Calculate mass of 2 mol H2O.","answer":"36.0 g"},
        {"topic":"Molar Mass","question":"Mass of 0.25 mol NaCl?","answer":"14.6 g"},
        {"topic":"Molar Mass","question":"Mass of 1.5 mol C6H12O6?","answer":"270.0 g"},
        {"topic":"Molar Mass","question":"Moles in 44 g of CO2?","answer":"1.0 mol"},
        {"topic":"Molar Mass","question":"Moles in 90 g of H2O?","answer":"5.0 mol"},

        # Empirical / Molecular Formula
        {"topic":"Empirical & Molecular Formula","question":"Empirical formula of CH2O?","answer":"CH2O"},
        {"topic":"Empirical & Molecular Formula","question":"Molecular formula if empirical = CH2O, Mr = 60?","answer":"C2H4O2"},
        {"topic":"Empirical & Molecular Formula","question":"Find empirical formula from 40%C, 6.7% H, 53.3% O","answer":"CH2O"},
        {"topic":"Empirical & Molecular Formula","question":"Molecular formula of C3H6?","answer":"C3H6"},
        {"topic":"Empirical & Molecular Formula","question":"Molecular formula if empirical = NH2, Mr = 34?","answer":"N2H4"},

        # Empirical Formula from Combustion Data
        {"topic":"Combustion Data","question":"A compound containing C and H is burned, giving 0.44g CO2 and 0.18g H2O. Find empirical formula.","answer":"CH2"},
        {"topic":"Combustion Data","question":"Combustion of 0.50g compound gives 1.10g CO2 and 0.45g H2O. Empirical formula?","answer":"C2H5"},
        {"topic":"Combustion Data","question":"0.72g sample yields 1.76g CO2 and 0.72g H2O. Empirical formula?","answer":"C3H4"},
        {"topic":"Combustion Data","question":"0.30g compound produces 0.88g CO2 and 0.18g H2O. Empirical formula?","answer":"CH4"},
        {"topic":"Combustion Data","question":"0.60g sample yields 1.32g CO2 and 0.54g H2O. Empirical formula?","answer":"C2H6"},

        # Molar mass from ideal gas
        {"topic":"Molar Mass from Ideal Gas","question":"Calculate molar mass if 1 mol occupies 22.7 dm3 at STP and mass = 44g","answer":"44 g/mol"},
        {"topic":"Molar Mass from Ideal Gas","question":"Mass = 88g, V = 45.4 dm3, P=1atm, T=273K. Find molar mass.","answer":"44 g/mol"},
        {"topic":"Molar Mass from Ideal Gas","question":"Gas of 2 mol, V=22.7 dm3, mass=64g. Find molar mass.","answer":"32 g/mol"},
        {"topic":"Molar Mass from Ideal Gas","question":"Mass 36g, V=22.7 dm3 at STP. Find molar mass.","answer":"18 g/mol"},
        {"topic":"Molar Mass from Ideal Gas","question":"0.5 mol occupies 11.35 dm3, mass = 11 g. Find molar mass.","answer":"22 g/mol"},

        # Titration calculations
        {"topic":"Titration","question":"25.0 cm3 0.1 M HCl neutralises 50.0 cm3 NaOH. Find NaOH concentration.","answer":"0.05 M"},
        {"topic":"Titration","question":"10 cm3 0.2 M H2SO4 neutralises 20 cm3 NaOH. Find NaOH concentration.","answer":"0.2 M"},
        {"topic":"Titration","question":"50 cm3 0.1 M HCl required to neutralise 25 cm3 NaOH. Find NaOH concentration.","answer":"0.2 M"},
        {"topic":"Titration","question":"30.0 cm3 0.1 M HCl neutralises 40.0 cm3 NaOH. Find NaOH concentration.","answer":"0.075 M"},
        {"topic":"Titration","question":"15 cm3 0.25 M HCl neutralises 25 cm3 NaOH. Find NaOH concentration.","answer":"0.15 M"},

        # Molar Concentration
        {"topic":"Molar Concentration","question":"Moles in 1 dm3 of 0.5 M NaCl?","answer":"0.5 mol"},
        {"topic":"Molar Concentration","question":"Concentration of 0.25 mol in 500 cm3?","answer":"0.5 M"},
        {"topic":"Molar Concentration","question":"Volume needed for 0.1 mol in 0.25 M?","answer":"0.4 dm3"},
        {"topic":"Molar Concentration","question":"Moles in 2 dm3 of 1 M HCl?","answer":"2 mol"},
        {"topic":"Molar Concentration","question":"Concentration of 0.05 mol in 250 cm3?","answer":"0.2 M"},

        # Avogadro's Law
        {"topic":"Avogadro's Law","question":"Volume of 1 mol gas at STP?","answer":"22.7 dm3"},
        {"topic":"Avogadro's Law","question":"Moles in 45.4 dm3 of gas at STP?","answer":"2 mol"},
        {"topic":"Avogadro's Law","question":"Volume of 0.25 mol gas at STP?","answer":"5.675 dm3"},
        {"topic":"Avogadro's Law","question":"Volume of 3 mol gas at STP?","answer":"68.1 dm3"},
        {"topic":"Avogadro's Law","question":"Moles in 11.35 dm3 gas at STP?","answer":"0.5 mol"},

        # Ideal Gas Equation
        {"topic":"Ideal Gas Equation","question":"Calculate n if P=1 atm, V=22.7 dm3, T=273 K, R=0.0821 L·atm·mol⁻¹·K⁻¹","answer":"1 mol"},
        {"topic":"Ideal Gas Equation","question":"Calculate V if n=2 mol, P=1 atm, T=273 K, R=0.0821","answer":"45.4 dm3"},
        {"topic":"Ideal Gas Equation","question":"Calculate P if n=1 mol, V=11.35 dm3, T=273 K, R=0.0821","answer":"2 atm"},
        {"topic":"Ideal Gas Equation","question":"n in 11.35 dm3 gas at 273 K and 1 atm?","answer":"0.5 mol"},
        {"topic":"Ideal Gas Equation","question":"V of 0.5 mol at 1 atm, 273 K?","answer":"11.35 dm3"},
    ]

if not st.session_state.questions:
    st.session_state.questions = generate_question_bank()
    random.shuffle(st.session_state.questions)

# -----------------------------
# Helper: check numeric/text answer with 3 sig fig tolerance
# -----------------------------
def check_answer(student_input, correct_answer):
    student_input = student_input.strip()
    correct_answer = correct_answer.strip()

    # Try numeric comparison with units
    num_unit_pattern = r"([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s*(.*)"
    correct_match = re.match(num_unit_pattern, correct_answer)
    student_match = re.match(num_unit_pattern, student_input)

    if correct_match and student_match:
        try:
            correct_value = float(correct_match.group(1))
            student_value = float(student_match.group(1))
        except:
            return False
        correct_unit = correct_match.group(2).strip().lower()
        student_unit = student_match.group(2).strip().lower()

        # Allow 0.5% tolerance for numeric answers
        if abs(student_value - correct_value)/correct_value <= 0.005 and correct_unit == student_unit:
            return True
        else:
            # Check 3 sig figs rounding
            if round(student_value, 3) == round(correct_value, 3) and correct_unit == student_unit:
                return True
            return False
    else:
        return student_input.lower() == correct_answer.lower()

# -----------------------------
# Display current question
# -----------------------------
q = st.session_state.questions[st.session_state.current_index]
st.markdown(f"### Topic: {q['topic']}")
st.markdown(f"**Question:** {q['question']}")

st.session_state.last_answer = st.text_input("Type your answer here:", value=st.session_state.last_answer)

if st.button("Submit Answer"):
    st.session_state.total_attempts += 1
    correct = check_answer(st.session_state.last_answer, q["answer"])
    st.session_state.answer_checked = True
    if correct:
        st.session_state.correct_count += 1
        st.success("Correct!")
    else:
        st.error(f"Incorrect. Correct Answer: {q['answer']}")

if st.session_state.answer_checked:
    if st.button("Next Question"):
        st.session_state.current_index += 1
        if st.session_state.current_index >= len(st.session_state.questions):
            st.success("You have completed all questions!")
            st.session_state.current_index = 0
        st.session_state.last_answer = ""
        st.session_state.answer_checked = False
        st.experimental_rerun()

# -----------------------------
# Sidebar Progress
# -----------------------------
st.sidebar.markdown(f"**Correct:** {st.session_state.correct_count}")
st.sidebar.markdown(f"**Total Attempts:** {st.session_state.total_attempts}")
