import streamlit as st
from modules.dictionary_generator import generate_dictionary
from modules.hash_analyzer import generate_hash
from modules.password_strength import analyze_password

st.title("Password Security Suite")
st.write("Educational password security analysis toolkit")

st.header("1. Dictionary Generator")
words = st.text_input("Enter sample words separated by commas")

if st.button("Generate Dictionary"):
    if words:
        result = generate_dictionary(words.split(","))
        st.write(result)
        st.success(f"Generated {len(result)} entries")

st.header("2. Hash Analyzer")
sample = st.text_input("Enter a sample password for hashing")

if st.button("Generate SHA-256 Hash"):
    if sample:
        st.code(generate_hash(sample))

st.info("This application uses sample inputs and educational demonstrations only.")
