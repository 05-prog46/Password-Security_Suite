def generate_dictionary(words):
    wordlist = set()

    for word in words:
        word = word.strip()
        if not word:
            continue

        wordlist.add(word)
        wordlist.add(word.upper())
        wordlist.add(word.lower())
        wordlist.add(word.capitalize())

    return sorted(wordlist)


def save_dictionary(wordlist, filename):
    with open(filename, "w") as file:
        for word in wordlist:
            file.write(word + "\n")


if __name__ == "__main__":
    sample_words = ["Cyber", "Secure", "Network", "Python", "Linux"]
    results = generate_dictionary(sample_words)
    save_dictionary(results, "data/sample_wordlist.txt")

    print("Dictionary generated successfully!")
    print("Total entries:", len(results))
    print("Saved in data/sample_wordlist.txt")
