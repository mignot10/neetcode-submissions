from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # s1 = sorted(s1)

        # l = 0
        # r = len(s1) - 1
        # while r < len(s2):
        #     sub_str = s2[l:r+1]
        #     if sorted(sub_str)== s1:
        #         return True
        #     l = l + 1
        #     r = r + 1 
        # return False 

        s1_count = Counter(s1)
        window_count = Counter(s2[:len(s1)])

        l = 0
        r = len(s1) - 1

        while r < len(s2):
            if window_count == s1_count:
                return True

            if r + 1 == len(s2):
                break

            window_count[s2[l]] -= 1
            window_count[s2[r + 1]] += 1
            l += 1
            r += 1
        return False

        
