class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        values = defaultdict(list)

        for string in strs:
            sorted_string = tuple(sorted(string))
            values[sorted_string].append(string)
            
        return list(values.values())