from googletrans import Translator

translator = Translator()

print("=== Language Translation Tool ===")

text = input("Enter text: ")
source = input("Source language (en/ta/hi): ")
target = input("Target language (en/ta/hi): ")

translated = translator.translate(text, src=source, dest=target)

print("\nTranslated Text:")
print(translated.text)
