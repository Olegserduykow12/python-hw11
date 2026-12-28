class Alphabet:
    def __init__(self, lang, letters):
        self.lang = lang
        self.letters = letters

    def print(self):
        print(f"Алфавіт ({self.lang}): {self.letters}")

    def letters_num(self):
        return len(self.letters)


class EngAlphabet(Alphabet):
    _letters_num = 26

    def __init__(self):
        super().__init__("En", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    def s_en_letter(self, letter):
        return letter.upper() in self.letters

    def letters_num(self):
        return EngAlphabet._letters_num

    @staticmethod
    def example():
        return "The quick brown fox jumps over the lazy dog."


# Тести (main)

if __name__ == "__main__":
    eng = EngAlphabet()

    # Виведення літер алфавіту
    eng.print()

    # Кількість літер в алфавіті
    print("Кількість літер:", eng.letters_num())

    # Перевірка належності літер до англійського алфавіту
    print("Літера F належить алфавіту:", eng.s_en_letter('F'))
    print("Літера Щ належить алфавіту:", eng.s_en_letter('Щ'))

    # Приклад тексту англійською мовою
    print("Приклад англійського тексту:", EngAlphabet.example())
