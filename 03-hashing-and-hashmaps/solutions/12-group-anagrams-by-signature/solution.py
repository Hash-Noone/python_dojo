"""
Solution for Drill 12: Group Anagrams by Signature
"""

def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = {}
    for word in words:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord('a')] += 1
        sig = tuple(counts)
        if sig not in groups:
            groups[sig] = []
        groups[sig].append(word)
    return list(groups.values())
