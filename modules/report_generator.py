from datetime import datetime
import os

def generate_audit_report():
    os.makedirs("reports", exist_ok=True)

    report_content = f"""
========================================
       PASSWORD SECURITY AUDIT REPORT
========================================

Project: Password Cracking & Credential Attack Suite
Date: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

1. DICTIONARY GENERATOR
Status: Completed
Description: Generated a sample dictionary using
uppercase, lowercase and capitalized word variations.

2. HASH ANALYZER
Status: Completed
Description: Generated and analyzed a sample SHA-256 hash.

3. BRUTE-FORCE SIMULATOR
Status: Completed
Description: Performed a local simulation using dummy
password data. No real accounts were accessed.

4. PASSWORD STRENGTH ANALYZER
Status: Completed
Description: Evaluated password length, character
variety and estimated entropy.

5. SECURITY RECOMMENDATIONS
- Use long and unique passwords.
- Avoid predictable words and patterns.
- Enable multi-factor authentication.
- Never reuse passwords across accounts.
- Use secure password hashing methods such as Argon2id.

========================================
           END OF REPORT
========================================
"""

    filename = "reports/password_security_audit.txt"

    with open(filename, "w") as report:
        report.write(report_content)

    print("Audit report generated successfully!")
    print("Report saved at:", filename)


if __name__ == "__main__":
    generate_audit_report()
