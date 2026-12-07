from modules.dictionary_generator import generate_dictionary, save_dictionary
from modules.hash_analyzer import analyze_password as analyze_hash
from modules.bruteforce_simulator import simulate_password_check
from modules.password_strength import analyze_password as check_strength
from modules.report_generator import generate_audit_report


def main():
    while True:
        print("\n================================")
        print("      PASSWORD SECURITY SUITE")
        print("================================")
        print("1. Dictionary Generator")
        print("2. Hash Analyzer")
        print("3. Brute-Force Simulator")
        print("4. Password Strength Analyzer")
        print("5. Generate Audit Report")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            words = ["Cyber", "Secure", "Network", "Python", "Linux"]
            results = generate_dictionary(words)
            save_dictionary(results, "data/sample_wordlist.txt")
            print("Dictionary generated successfully!")
            print("Total entries:", len(results))

        elif choice == "2":
            analyze_hash("CyberTest123")

        elif choice == "3":
            dummy_password = "Cyber123"
            sample_guesses = [
                "password",
                "admin123",
                "Python123",
                "Cyber123"
            ]
            simulate_password_check(dummy_password, sample_guesses)

        elif choice == "4":
            check_strength("CyberSecure@2026")

        elif choice == "5":
            generate_audit_report()

        elif choice == "6":
            print("Thank you for using Password Security Suite!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
