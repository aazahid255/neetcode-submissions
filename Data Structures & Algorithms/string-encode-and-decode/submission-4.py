# input : list of strings
# output: list of strings
# edge cases: no strings at all in list, only one string in list, numbers in string?, what characters are guaranteed to not be in the string? 

# in encode, we intialize an empty string. go through the list of strings
# when we are about to read a string, add a separfator char #, then its length, and then the actual string. once we do this with all strings, return that string
# in decode, intialize a list
# loop through our string, when we see a separator char, we go to the next char and record how many iteariotns we need, and then we add each char bit by bit to a string. once we reach a separator char again, add the current string to a list and rebuild

class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s))
            encoded_string += "#"
            encoded_string += s
        return encoded_string

    #       5#Hello5#World
        
    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + 1
            cur_str = s[i:i+length]
            i = i + length
            decoded_strs.append(cur_str)
        return decoded_strs
        



