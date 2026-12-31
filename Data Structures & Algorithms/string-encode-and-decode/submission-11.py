class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_word = []

        for e in strs:
            encoded_word.append(str(len(e)) + '#' + e)
        return ''.join(encoded_word)


    def decode(self, s: str) -> List[str]:
        ans = []
        num = ''
        i = 0

        while i < len(s):
            if s[i] == '#':
                print(num)
                ans += [s[(i+1) : (i + 1 + int(num))]]
                i += int(num) + 1
                num = ''
            else:
                num += s[i]
                i += 1
        return ans
