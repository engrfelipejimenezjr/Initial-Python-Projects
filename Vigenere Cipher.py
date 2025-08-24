text = 't lbbk yzu yuxewir vumpngor!'
custom_key = 'langga'

def vigenere(message,key,direction=1):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    key_index = 0
    final_message = ''

    for char in message.lower():
        if not char.isalpha():
            final_message += char
        
        else:
            key_char = key[key_index % len(key)] 
            key_index += 1 
            
            index = alphabet.find(char)
            offset = alphabet.index(key_char)
            new_index = (index + offset*direction) % len(alphabet)

            final_message += alphabet[new_index]
    
    return final_message

def encrypt(message,key):
    encryption = vigenere(message,key)
    print(f'Text: {message}\nKey: {key}\nEncryption: {encryption}')

def decrypt(message,key):
    decryption = vigenere(message,key,-1)
    print(f'Text: {message}\nKey: {key}\nDecryption: {decryption}')

decrypt(text,custom_key)