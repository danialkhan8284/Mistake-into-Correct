from spellchecker import SpellChecker

class SpellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()

    def correct_text(self, text):
        words = text.split()
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f"Correcting {word} to {corrected_word} ") 
                corrected_words.append(corrected_word)

        return ''.join(corrected_word)
    
    def run(self):
        print("\n ---Spell Checker---")

        while True:
            text = input("Enter the text to check (or 'exit' to quite)")

            if text.lower() == "exit":
                print("Closing App")
                break
            corrected_text = self.correct_text(text)
            print(f"Corrected: {corrected_text}")

if __name__ == "__main__":
    SpellCheckerApp().run()