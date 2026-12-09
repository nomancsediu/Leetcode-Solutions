class Solution:
    def intToRoman(self, num: int) -> str:
        # Ordered value-symbol pairs, including subtractive forms
        vals = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
        res = []
        for value, symbol in vals:
            # Append as many symbols as fit
            while num >= value:
                res.append(symbol)
                num -= value
            if num == 0:
                break
        return "".join(res)
