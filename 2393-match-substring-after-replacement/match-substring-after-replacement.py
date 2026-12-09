class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        allowed = [[False] * 128 for _ in range(128)]
        for c in range(128):
            allowed[c][c] = True
        for old_ch, new_ch in mappings:
            allowed[ord(old_ch)][ord(new_ch)] = True
        s_codes = [ord(c) for c in s]
        sub_codes = [ord(c) for c in sub]
        n, m = len(s_codes), len(sub_codes)
        for i in range(n - m + 1):
            for j in range(m):
                if not allowed[sub_codes[j]][s_codes[i + j]]:
                    break
            else:
                return True
        return False