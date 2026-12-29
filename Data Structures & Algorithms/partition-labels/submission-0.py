# input: string s
# output: list of integers
# edge cases: empty string, just a string of one char, all lowercase, 
# "xyxdjfkdjkdxxxxx"

# hash set
# cur set, running set
# sliding window
# have a left pionter, and a right pionter
# start building from the right if we have already seen this letter, we HAVE to "collapse" the current string into the last seen index. so just record cur string length as cur index - last index of this letter. 
# everytime we see a brand new character, we can start a new string
# if its one we've alerady seen, collapse the satring
# how do we record this into our list of itneger output tho?

# create a map that records each character, and the last tiem its seen in the mpa
# than we walk therough the string
# set our start pionter to 0
# set our end pointer to 0
# at each iteration, set end to the max of end or the last seen index of the current character
# if i == end, we will not see the same character from this sequence agiam, so append our length
# do this until we have iterated through the whole array 

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        output = []
        last_seen = {}
        for i in range(len(s)):
            if s[i] in last_seen:
                last_seen[s[i]] = max(i, last_seen[s[i]])
            else:
                last_seen[s[i]] = i # {x: 3, y: 4, b: 9, z: 7, i :10, s: 11, l :12}
        end = 0
        start = 0
        for i in range(len(s)):
            end = max(end, last_seen[s[i]])
            if end == i: # i = 6, end = 9, start = 4
                output.append(end - start + 1)
                start = end + 1
        return output

        