class Solution:
    def numberToWords(self, num: int) -> str:

        if num == 0:
            return "Zero"

        below_20 = [
            "", "One", "Two", "Three", "Four",
            "Five", "Six", "Seven", "Eight", "Nine",
            "Ten", "Eleven", "Twelve", "Thirteen",
            "Fourteen", "Fifteen", "Sixteen",
            "Seventeen", "Eighteen", "Nineteen"
        ]

        tens = [
            "", "", "Twenty", "Thirty", "Forty",
            "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
        ]

        def convert(n):
            if n == 0:
                return ""

            elif n < 20:
                return below_20[n]

            elif n < 100:
                return tens[n // 10] + (
                    " " + convert(n % 10) if n % 10 else ""
                )

            else:
                return below_20[n // 100] + " Hundred" + (
                    " " + convert(n % 100) if n % 100 else ""
                )

        result = []

        units = ["", "Thousand", "Million", "Billion"]

        i = 0

        while num > 0:
            group = num % 1000

            if group:
                words = convert(group)

                if units[i]:
                    words += " " + units[i]

                result.append(words)

            num //= 1000
            i += 1

        return " ".join(result[::-1])