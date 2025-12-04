from translate import Translator

translator = Translator(to_lang='id')
text = 'Hello, how are you'

translation = translator.translate(text)

print(translation)