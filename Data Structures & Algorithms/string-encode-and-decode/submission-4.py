class Solution:

    def encode(self, strs: List[str]) -> str:
        code = ""
        delim = "#"
        for word in strs:
            code += str(len(word)) + delim + word
        return code


    def decode(self, s: str) -> List[str]:
        # 5Hello5World
        words = []
        delim = "#"
        i = 0
        while i < len(s):
            j = i
            # find the length
            while s[j] != delim:
                j += 1
            length = int(s[i:j]) # len of the word
        
            word = s[j+1 : j + 1 + length]
            words.append(word)
            i = j + 1 + length
        return words

