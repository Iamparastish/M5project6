class RomanConverter:
    def __init__(self, number):
        self.number = number

    def int_to_roman(self):
        num = self.number
        
        roman_values = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]

        roman = ""

        for value, symbol in roman_values:
            while num >= value:
                roman += symbol
                num -= value

        return roman


# Taking input from the user
number = int(input("Enter an integer: "))

# Creating object of the class
converter = RomanConverter(number)

# Display Roman numeral
print("Roman Numeral:", converter.int_to_roman())