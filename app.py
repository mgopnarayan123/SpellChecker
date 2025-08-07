
from spellchecker import SpellChecker

#Creating App class
class SpellCheckerApp:
    def __init__(self):
        self.spell=SpellChecker()
    def correct_text(self,text):
        words=text.split() 
        corrected_words=[]
        for word in words:
            corrected_word=self.spell.correction(word)
            if corrected_word!=word.lower():
                print(f"corrected '{word}' to '{corrected_word}'")
                corrected_words.append(corrected_word)

 # returning Correected Text
        return ' '.join(corrected_words)        

    def run(self):
     print("\n Welcome to Spell Checker App!")
     while True:
        text=input("Enter text to check (or type 'exit to quit)=")
        if text.lower()=='exit':
            print("Thank you for using Spell Checker App!")
            break
        corrected_text=self.correct_text(text)
        print(f'corrected Text:{corrected_text}') 


if __name__=='__main__':
    SpellCheckerApp().run()