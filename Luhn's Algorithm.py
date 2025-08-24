def verify(card_number):
    reversed_card_number = card_number[::-1]
    odd_digits = reversed_card_number[::2]
    even_digits = reversed_card_number[1::2]
  
    sum_of_odd_digits = 0
  
    for digit in odd_digits:
        sum_of_odd_digits += int(digit)

    sum_of_even_digits = 0

    for digit in even_digits:
        number = int(digit)*2
        if number >= 10:
            number = (number//10) + (number % 10)
        sum_of_even_digits += number

    total = sum_of_odd_digits + sum_of_even_digits

    return total % 10 == 0

def card_type(card_number):
    if card_number[0] == '4':
        return 'Visa'
    
    elif card_number[:2] in ('34', '37'):
        return 'American Express'
    
    elif 51 <= int(card_number[:2]) <= 55:
        return 'MasterCard'
    
    elif 2221 <= int(card_number[:4]) <= 2720:
        return 'MasterCard'
    
    else:
        return 'Unknown'

    
def main():
    card_number = '4539-1488-0343-6467'
    card_translation = str.maketrans({'-':'',' ':''})
    translated_card_number = card_number.translate(card_translation)
    type = card_type(translated_card_number)
  
    if verify(translated_card_number):
        print(f'Card Number: {card_number}\nType: {type}\nResult: VALID!')
    
    else:
        print(f'Card Number: {card_number}\nResult: INVALID!')

main()