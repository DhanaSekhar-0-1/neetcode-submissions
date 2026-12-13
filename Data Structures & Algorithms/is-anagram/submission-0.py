from collections import Counter

class Solution:

    def isAnagram(self, s: str, t: str) -> bool:

        clean = lambda s: ''.join(
            ch.lower() for ch in s if ch.isalnum()
    )

        return Counter(clean(s)) == Counter(clean(t))