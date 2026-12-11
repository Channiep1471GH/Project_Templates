def num_to_roman_numeral_fn(in_num):

    roman_numerals = {
        1000: "M",
        900: "CM",
        500: "D",
        400: "CD",
        100: "C",
        90: "XC",
        50: "L",
        40: "XL",
        10: "X",
        9: "IX",
        5: "V",
        4: "IV",
        1: "I",
    }

    result : str  = ""
    user_num: int = in_num
    display_num = user_num
    result = ""

    for value, numeral in roman_numerals.items():
        while user_num >= value:
#while the number is greater than the total number loop
            result += numeral
# add the roman numeral for the dictionary
            user_num -= value
# minus form the total and keep going in the loop

    print(f'The number was -{display_num}- and in Roman Numerals it is {result}')
    return result

def roman_numeral_to_num_fn(roman_code: str):
    roman_numerals = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000,
        }
        # Smaller ser of numerals to work with

    roman_code = roman_code.upper().strip()
    def loop (roman_code ):
        num_total = 0
        for i, char in enumerate(roman_code):
            current = roman_numerals[char]
            # If the next symbol has a larger value
            if i + 1 < len(roman_code) and current < roman_numerals[roman_code[i + 1]]:
                #subtract else
                num_total -= current
            else:
                #Add it
                num_total += current
        return num_total



    def p_w (roman_code:str):
        from itertools import pairwise
        num_total =0
        for cur_val, next_val in pairwise(roman_code):
            current = roman_numerals[cur_val]
            if current < roman_numerals[next_val]:
                # subtract else
                num_total -= current
            else:
                # Add it
                num_total += current
        num_total+= roman_numerals[roman_code[-1]]
        return num_total


    return loop(roman_code)

def converter(line):
    try:
        number = int(line)
        return num_to_roman_numeral_fn(number)
    except ValueError:
        pass
    return roman_numeral_to_num_fn(line)



import fileinput
for line in fileinput.input(encoding="utf-8"):
    print(converter(line))





# with open("Inputfile.txt", "r", encoding="utf-8") as f:
#         roman_code = f.read()
#         try:
#             number = int(roman_code)
#             num_to_roman_numeral_fn(number)
#         except ValueError:
#             print(roman_code)
#         num = roman_numeral_to_num_fn(roman_code)
#         print(num)

