
import streamlit as st
import hashlib
import math
from datetime import datetime

st.set_page_config(page_title="Password Security Suite", page_icon="🔐")

st.title("🔐 Password Security Suite")
st.write("Educational Password Security Analysis Toolkit")

if "audit_results" not in st.session_state:
    st.session_state.audit_results = []

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Dictionary Generator",
        "Hash Analyzer",
        "Brute-Force Simulator",
        "Password Strength Analyzer",
        "Audit Report Generator"
    ]
)

def save_result(name, result):
    st.session_state.audit_results.append(
        f"{name}: {result}"
    )

# MODULE 1
if menu == "Dictionary Generator":
    st.header("1. Dictionary Generator")
    words = st.text_input(
        "Enter sample words separated by commas",
        "Cyber, Secure, Network, Python, Linux"
    )

    if st.button("Generate Dictionary"):
        word_list = [w.strip() for w in words.split(",") if w.strip()]
        results = []

        for word in word_list:
            results.extend([
                word.lower(),
                word.capitalize(),
                word.upper()
            ])

        results = list(dict.fromkeys(results))
        st.success(f"Generated {len(results)} entries")
        st.write(results)
        st.download_button(
            "Download Wordlist",
            "\n".join(results),
            file_name="sample_wordlist.txt"
        )
        save_result("Dictionary Generator", f"{len(results)} entries generated")

# MODULE 2
elif menu == "Hash Analyzer":
    st.header("2. Hash Analyzer")
    sample = st.text_input(
        "Enter a dummy sample password",
        type="password"
    )

    if st.button("Generate SHA-256 Hash"):
        if sample:
            hashed = hashlib.sha256(sample.encode()).hexdigest()
            st.code(hashed)
            st.success("SHA-256 hash generated successfully")
            st.caption("This is a one-way hash demonstration.")
            save_result("Hash Analyzer", "SHA-256 hash generated")

# MODULE 3
elif menu == "Brute-Force Simulator":
    st.header("3. Brute-Force Simulator")
    st.info("A controlled demonstration using a fixed dummy password and sample guesses only.")

    if st.button("Run Simulation"):
        target = "Cyber123"
        guesses = [
            "password", "admin123", "cyber",
            "Cyber123", "welcome"
        ]

        found = False
        for attempt, guess in enumerate(guesses, start=1):
            st.write(f"Attempt {attempt}: {guess}")
            if guess == target:
                st.success(f"Dummy password matched in {attempt} attempts!")
                found = True
                break

        if not found:
            st.warning("No match found in the sample guesses.")

        save_result("Brute-Force Simulator", "Dummy simulation completed")

# MODULE 4
elif menu == "Password Strength Analyzer":
    st.header("4. Password Strength Analyzer")
    st.warning("Use a made-up sample password. Do not enter a real password.")

    password = st.text_input("Enter a sample password", type="password")

    if st.button("Analyze Password"):
        if password:
            score = 0
            score += len(password) >= 8
            score += len(password) >= 12
            score += any(c.islower() for c in password)
            score += any(c.isupper() for c in password)
            score += any(c.isdigit() for c in password)
            score += any(not c.isalnum() for c in password)

            if score <= 2:
                strength = "Weak"
            elif score <= 4:
                strength = "Moderate"
            else:
                strength = "Strong"

            st.metric("Password Strength", strength)
            st.write(f"Length: {len(password)} characters")
            st.write(f"Criteria met: {score}/6")

            if len(password) > 0:
                pool = 0
                if any(c.islower() for c in password):
                    pool += 26
                if any(c.isupper() for c in password):
                    pool += 26
                if any(c.isdigit() for c in password):
                    pool += 10
                if any(not c.isalnum() for c in password):
                    pool += 32

                entropy = len(password) * math.log2(pool) if pool else 0
                st.write(f"Estimated theoretical entropy: {entropy:.2f} bits")

            st.caption("This is a basic educational estimate, not a guarantee of password security.")
            save_result("Password Strength Analyzer", f"Strength rated {strength}")

# MODULE 5
elif menu == "Audit Report Generator":
    st.header("5. Audit Report Generator")
    st.write("Generate a report from the demonstrations performed in this session.")

    if st.button("Generate Audit Report"):
        report = [
            "PASSWORD SECURITY SUITE - AUDIT REPORT",
            f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "Project: Educational Password Security Analysis Toolkit",
            "Scope: Sample inputs and controlled demonstrations only.",
            "",
            "ACTIVITY SUMMARY"
        ]

        if st.session_state.audit_results:
            report.extend(st.session_state.audit_results)
        else:
            report.append("No module activities recorded in this session.")

        report.extend([
            "",
            "SECURITY NOTE",
            "This project uses dummy sample data. It does not access real accounts",
            "or extract operating-system credentials."
        ])

        report_text = "\n".join(report)
        st.text_area("Generated Report", report_text, height=250)
        st.download_button(
            "Download Audit Report",
            report_text,
            file_name="password_security_audit.txt"
        )
        st.success("Audit report generated successfully!")

st.divider()
st.caption("Educational use only | Controlled sample demonstrations")
