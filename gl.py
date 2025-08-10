import asyncio
from googletrans import Translator

async def main():
    sen = input('Enter the sentence: ')
    lang = input('Your lang: ')
    convert = input('Convert this lang: ')

    k = Translator()
    output = await k.translate(sen, src=lang, dest=convert)  # await here
    print(output.text)

asyncio.run(main())

      