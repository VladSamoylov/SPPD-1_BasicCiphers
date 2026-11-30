ANSI_COLOR_RESET = "\u001B[0m"
ANSI_COLOR_RED = "\u001B[31m"
ANSI_COLOR_GREEN = "\u001B[32m"
ANSI_COLOR_YELLOW = "\u001B[33m"
ANSI_COLOR_BLUE = "\u001B[34m"

def loadTextFromFile(filePath):
    with open(filePath, 'r', encoding='utf-8') as file:
        text = file.read()
    return text

def saveTextToFile(filePath, text):
    with open(filePath, 'w', encoding='utf-8') as file:
        file.write(text)

def generatePolybusSquare(key, alphabet, printSquare=True):
    square = []
    for char in key:
        if char not in square: square.append(char)
    for char in alphabet:
        if char not in square: square.append(char)
    if printSquare:
        print(f"{ANSI_COLOR_YELLOW}Generated Polybus Square:{ANSI_COLOR_RESET}")
        for i in range(0, len(square), 5):
            print(square[i:i+5])
    return square
        
def Encryption(key, text):
    alphabet = "abcdefghiklmnopqrstuvwxyz".upper()
    numbers = {1: 'ONE', 2: 'TWO', 3: 'THREE', 4: 'FOUR', 5: 'FIVE', 6: 'SIX', 7: 'SEVEN', 8: 'EIGHT', 9: 'NINE', 0: 'ZERO', '+': 'PLUS', '-': 'MINUS', '*': 'MULTIPLY', '/': 'DIVIDE', '=': 'EQUALS' }
    key = key.upper()
    key = key.replace("J", "I")
    for digit, word in numbers.items():
        key = key.replace(str(digit), word)
    print(f"{ANSI_COLOR_BLUE}Start text before processing:\n{ANSI_COLOR_RESET}", text)
    text = text.upper()
    text = text.replace("J", "I")
    for digit, word in numbers.items():
        text = text.replace(str(digit), word)
    for char in text:
        if char not in alphabet:
            text = text.replace(char, "")
    print(f"{ANSI_COLOR_YELLOW}Start text after processing:\n{ANSI_COLOR_RESET}", text)
    square = generatePolybusSquare(key, alphabet)
    textEncrypted = ""
    for char in text:
        index = square.index(char)
        newIndex = (index + 5) % len(square)
        textEncrypted += square[newIndex]
    return textEncrypted

def Decryption(key, textEncrypted):
    alphabet = "abcdefghiklmnopqrstuvwxyz".upper()
    numbers = {1: 'ONE', 2: 'TWO', 3: 'THREE', 4: 'FOUR', 5: 'FIVE', 6: 'SIX', 7: 'SEVEN', 8: 'EIGHT', 9: 'NINE', 0: 'ZERO', '+': 'PLUS', '-': 'MINUS', '*': 'MULTIPLY', '/': 'DIVIDE', '=': 'EQUALS' }
    key = key.upper()
    key = key.replace("J", "I")
    for digit, word in numbers.items():
        key = key.replace(str(digit), word)
    square = generatePolybusSquare(key, alphabet, printSquare=False)
    textDecrypted = ""
    for char in textEncrypted:
       index = square.index(char)
       newIndex = (index - 5) % len(square)
       textDecrypted += square[newIndex]
    textDecryptedR = ""
    for index, char in enumerate(textDecrypted):
        if index % 5 == 0: textDecryptedR += " "
        textDecryptedR += char

    return textDecrypted, textDecryptedR
    
def FrequencyAnalysis(textEncrypted):
    mapping = {}
    eng_frequency = {
        'A': 0.0856, 'B': 0.0139, 'C': 0.0279, 'D': 0.0378, 'E': 0.1304,
        'F': 0.0289, 'G': 0.0199, 'H': 0.0528, 'I': 0.0640, 'K': 0.0042,
        'L': 0.0339, 'M': 0.0249, 'N': 0.0707, 'O': 0.0797, 'P': 0.0199,
        'Q': 0.0012, 'R': 0.0677, 'S': 0.0607, 'T': 0.1045, 'U': 0.0249,
        'V': 0.0092, 'W': 0.0149, 'X': 0.0017, 'Y': 0.0199, 'Z': 0.0008
    }
    eng_frequencySorted = sorted(eng_frequency.items(), key=lambda x: x[1], reverse=True)
    totalLen = len(textEncrypted)
    frequency = {}
    for char in textEncrypted:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    for char in frequency:
        frequency[char] = frequency[char] / totalLen
    frequencySorted = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    print(f"\n{ANSI_COLOR_YELLOW}Frequency analysis of the encrypted text:{ANSI_COLOR_RESET}")
    print(f"{ANSI_COLOR_GREEN}{'i':<5}{'Char':<5} {'Freq':<10} {'Eng Char':<10} {'Eng Freq':<10}{ANSI_COLOR_RESET}")
    for i in range(len(frequencySorted)):
        char, freq = frequencySorted[i]
        eng_char, eng_freq = eng_frequencySorted[i] if i < len(eng_frequencySorted) else ('', 0)
        print(f"{i:<5} {char:<5} {freq:<10.4f} {eng_char:<10} {eng_freq:<10.4f}")
        mapping[char] = eng_char
    print(f"\n{ANSI_COLOR_YELLOW}Mapping of characters based on frequency analysis:{ANSI_COLOR_RESET}")
    for char, eng_char in mapping.items():
        print(f"{char} -> {eng_char}")
    textDecrypted = ""
    for char in textEncrypted:
        textDecrypted += mapping[char]
    textDecryptedR = ""
    for index, char in enumerate(textDecrypted):
        if index % 5 == 0: textDecryptedR += " "
        textDecryptedR += char

    return textDecrypted, textDecryptedR

def CompareTexts(textDecrypted, textDecryptedFreqA):
    totalLen = len(textDecrypted)
    matches = 0
    if textDecrypted == textDecryptedFreqA:
        print(f"{ANSI_COLOR_GREEN}The texts are identical.{ANSI_COLOR_RESET}")
    else:
        for i in range(totalLen):
            if textDecrypted[i] == textDecryptedFreqA[i]: matches += 1
        matchPercentage = (matches / totalLen) * 100
        print(f"{ANSI_COLOR_RED}Match percentage of texts: {matchPercentage:.2f}%{ANSI_COLOR_RESET}")

def main():
    key = "gtasix"
    text = loadTextFromFile("./input.txt")
    #text = loadTextFromFile("./input2.txt")

    textEncrypted = Encryption(key, text)
    print(f"{ANSI_COLOR_GREEN}Encrypted text:\n{ANSI_COLOR_RESET}", textEncrypted)
    saveTextToFile("./encrypted.txt", textEncrypted)

    textEncrypted = loadTextFromFile("./encrypted.txt")
    textDecryptedRaw, textDecrypted = Decryption(key, textEncrypted)
    print(f"{ANSI_COLOR_RED}Decrypted text:\n{ANSI_COLOR_RESET}", textDecrypted)
    saveTextToFile("./decrypted.txt", textDecrypted)

    textDecryptedFreqARaw, textDecryptedFreqA = FrequencyAnalysis(textEncrypted)
    saveTextToFile("./decryptedFreqAnalysis.txt", textDecryptedFreqA)
    print(f"{ANSI_COLOR_BLUE}Decrypted text using frequency analysis:\n{ANSI_COLOR_RESET}", textDecryptedFreqA)
    
    CompareTexts(textDecryptedRaw, textDecryptedFreqARaw)

if __name__ == "__main__":
    main()