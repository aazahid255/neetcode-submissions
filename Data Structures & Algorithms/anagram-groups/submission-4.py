# input: list of strings
# outout: list of list of strings, all anagrams are grouped tg
# edge cases: strs empty: return empty list, strs just one string, return just one list bc thats just  a string of itself, empty strings are anagrams of other empty strings
# can they all be lowercase? are there only letters, or are numbers there too? return as list of lists? 

# hash map? count frequecnes of each word, and use that as the key, and then add strings to the value for each key. these lists at each key are our "groups" of anagrams. can either use hash maps as the key, or use an array of length 26 that represents each char in the alphabet

# loop through strs
# initialize a freq_map
# before looping through each c in strs, initialize a freq mpa array of 26 chars for the key, all set to 0
# do the c - ord('a') thing to increment each part of the array
# at the end, find the key in the map, and append the current str
# once our map is built, we intiailze a result array
# loop through each key, and add its value as a list to the array
# return this list of lists



class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {} # [1, 2, 3]: ["a", "b"]
        for s in strs:
            freq_map = [0] * 26
            for c in s:
                freq_map[ord(c) - 97] += 1 # a: 1, 
            freq_key = tuple(freq_map)
            if freq_key in anagrams:
                anagrams[freq_key].append(s)
            else:
                anagrams[freq_key] = [s]
        result = []
        for key in anagrams.keys():
            result.append(anagrams[key])
        return result
            

        