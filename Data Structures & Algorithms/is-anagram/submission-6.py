class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_sets = collections.defaultdict(int)
        t_sets = collections.defaultdict(int)
        
        for i in range(len(s)):
            s_sets[s[i]] += 1

        for i in range(len(t)):
            t_sets[t[i]] += 1

        return s_sets == t_sets