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

 #   count = 0

 #   while count < 5:
 #       print(count)
 #       count += 1  # Updates the variable to prevent an infinite loop
    user_num : int = 0
    result : str  = ""

    user_num = in_num
    display_num = user_num
    result = ""

    for value, numeral in roman_numerals.items():
        while user_num >= value:
#while the number is greater than the total number loop
            result += numeral
# add the roman numeral for the dictionary
            user_num -= value
# minus form the total and keep going in the loop
            print(result,user_num)
# print the build up of Roman numeral and print next number to get

    print(f'The number was -{display_num}- and in Roman Numerals it is {result}')


def roman_numeral_to_num_fn(roman_code):
        print(roman_code)




with open("Inputfile.txt", "r", encoding="utf-8") as f:
        roman_code = f.read()
        number = int(f.read())
        print(roman_code)
        num_to_roman_numeral_fn(number)
        roman_numeral_to_num_fn(roman_code)

