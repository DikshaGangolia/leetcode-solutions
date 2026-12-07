class Solution(object):
    def minimumBuckets(self, hamsters):
        chars = list(hamsters)
        n = len(chars)
        buckets = 0
        for i in range(n):
            if chars[i] == 'H':
                if i > 0 and chars[i - 1] == 'B':
                    continue
                if i + 1 < n and chars[i + 1] == '.':
                    chars[i + 1] = 'B'
                    buckets += 1
                elif i > 0 and chars[i - 1] == '.':
                    chars[i - 1] = 'B'
                    buckets += 1
                else:
                    return -1
        return buckets