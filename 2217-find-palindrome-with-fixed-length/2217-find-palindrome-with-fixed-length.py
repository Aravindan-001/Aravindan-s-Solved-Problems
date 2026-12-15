class Solution:
    def kthPalindrome(self, queries: List[int], intLength: int) -> List[int]:

        half = (intLength + 1) // 2
        start = 10 ** (half - 1)
        limit = 10 ** half

        answer = []

        for q in queries:
            num = start + q - 1

            if num >= limit:
                answer.append(-1)
                continue

            s = str(num)

            if intLength % 2 == 0:
                palindrome = s + s[::-1]
            else:
                palindrome = s + s[-2::-1]

            answer.append(int(palindrome))

        return answer