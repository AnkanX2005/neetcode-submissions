class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashmap = defaultdict(list)

        for word in strs:
            sorted_words = sorted(word)
            sorted_word = ''.join(sorted_words)
            hashmap[sorted_word].append(word)

        return list(hashmap.values())   