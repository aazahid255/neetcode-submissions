# input: string s, integer k
# output: length of longest string with only unique charcters with k replacements
# edge cases: emptry s, k = 0?, k = 1, k > length of string, only one character in string return 1

# hash map 
# keep track of most feequently occuring char in the sequence, we dont ever replace this
# if we see a character that isnt the most frequenet, increment its char in the freq map, and then decrement k for the current window (bc this is a k replacement we can make)
# if the current windows "k" count ever drops below 0, we can no longer make a sequence, in this case we keep moving the left char until a distinct char falls off
# to get key and value of highest occuring: top_item = max(freq.items(), key=lambda item: item[1])


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        left = 0
        max_len = 0
        for right in range(len(s)): # left = 0, right = 0
            freq[s[right]] += 1 # {X: 2, Y: 2}
            max_val = max(freq.values())
            while (right - left + 1) - max_val > k:
                freq[s[left]] -= 1
                left += 1
                max_val = max(freq.values())
            max_len = max(max_len, right - left + 1)
        return max_len
                    

        