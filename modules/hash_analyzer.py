import hashlib


def generate_hash(password):
    encoded_password = password.encode()
    hash_value = hashlib.sha256(encoded_password).hexdigest()
    return hash_value


def identify_hash(hash_value):
    if len(hash_value) == 64:
        return "Possibly SHA-256"

    elif len(hash_value) == 32:
        return "Possibly MD5"

    else:
        return "Unknown or unsupported format"


def analyze_password(password):
    hash_value = generate_hash(password)

    print("\nPassword Hash Analysis")
    print("----------------------")
    print("Generated Hash:", hash_value)
    print("Hash Length:", len(hash_value))
    print("Identified Format:", identify_hash(hash_value))


if __name__ == "__main__":
    sample_password = "CyberTest123"

    analyze_password(sample_password)
