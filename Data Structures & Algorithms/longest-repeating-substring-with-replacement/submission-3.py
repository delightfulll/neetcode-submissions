class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        longest = 0
        L = 0

        for R in range(len(s)):
            freq[s[R]] += 1

            maxfreq = max(freq.values())
            window = R - L + 1
            replacements = window - maxfreq

            while replacements > k:
                freq[s[L]] -= 1
                L += 1
                window = R - L + 1
                maxfreq = max(freq.values())
                replacements = window - maxfreq


            #recalculate the new max freq
            maxfreq = max(maxfreq, max(freq.values()))

            longest = max(longest, window)

        return longest
