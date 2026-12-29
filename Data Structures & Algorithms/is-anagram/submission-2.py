class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # edge case, different lengths
        if len(s) != len(t):
            return False
        
        # working with equal lenghts now
        counts = {}
        # construct map
        for i in range(len(s)):
            current_char = s[i]
            if counts.get(current_char) is None:
                counts[current_char] = [1, 0]
            else:
                # just increment the count 
                counts.get(current_char)[0] += 1
        
        for i in range(len(s)):
            current_char = t[i]
            if counts.get(current_char) is None:
                # char is not in other string
                return False
            else:
                # char is in other string too, inc count
                counts.get(current_char)[1] += 1
        
        # do the counts equal?
        counts_lists = counts.values()
        for e in counts_lists:
            if e[0] != e[1]:
                return False
        
        return True
        

