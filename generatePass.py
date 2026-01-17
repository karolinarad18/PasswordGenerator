import random
import string

special_chars = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"
def get_userWords()-> list[str]:
    words = []
    count = int(input("How many word do you want your password to be made of?(Number): "))
    for i in range(count):
        word = input(f"Type a word{i+1}:").strip()
        while not word:
            word = input(f"Type a word{i+1}:").strip()
        words.append(word)
    return words

def mutate_word(word: str) -> str:
    length = len(word)
    idx = random.randint(0, length - 1)
    rand_char = chr(random.randint(33, 126))
    return word[:idx] + rand_char + word[idx + 1:]

def generate_single_password(words: list[str]) -> str:
    howManyWords = len(words)
    passwords = []

    # mutate first word
    firstWordNum = random.randint(0, howManyWords - 1)
    firstWord = words[firstWordNum]
    passwords.append(mutate_word(firstWord))

    # mutate the rest
    for word in words:
        if word != firstWord:
            passwords.append(mutate_word(word))

    # connecting all passwords
    return "".join(passwords)

# gennerating multiple passwords
def generatePass() -> list[str]:
    words = get_userWords()
    howManyPass = int(input("How many passwords do you want to generate? "))
    returnedPasswords = []

    for _ in range(howManyPass):
        password = generate_single_password(words)
        returnedPasswords.append(password)

    print(f"Your words: {words}")
    return returnedPasswords

def ensureStrength():
    passwords = generatePass()
    changed = []

    print("----------\nPasswords changed to have at least 2 digits, one uppercase, one lowercase, and one special character")


    for p in passwords:

        p = list(p)
        digits = [c for c in p if c.isdigit()]
        #AT LEAST 2 NUMBERS
        while len(digits)<2:
            idx = random.randint(0, len(p) - 1)
            p[idx] = str(random.randint(0, 9))
            digits = [c for c in p if c.isdigit()]
        #CAPITAL LETTER
        if not any(c.isupper() for c in p):
            idx = random.randint(0, len(p) - 1)
            p[idx] = random.choice(string.ascii_uppercase)

        #LOWER LETTER
        if not any(c.islower() for c in p):
            idx = random.randint(0, len(p) - 1)
            p[idx] = random.choice(string.ascii_lowercase)

        #SPECIAL CHAR
        if not any(c in special_chars for c in p):
            idx = random.randint(0, len(p) - 1)
            p[idx] = random.choice(special_chars)

        changed.append("".join(p))
    print(changed)

ensureStrength()