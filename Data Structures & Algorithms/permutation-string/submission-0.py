class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        freq1 = {}

        for char1 in s1:
            freq1[char1] = freq1.get(char1, 0) + 1

        window_size = len(s1)

        for i in range(len(s2) - window_size + 1):

            freq2 = {}
            for j in range(i, i + window_size):
                char = s2[j]
                freq2[char] = freq2.get(char, 0) + 1

            if freq1 == freq2:
                return True

        return False