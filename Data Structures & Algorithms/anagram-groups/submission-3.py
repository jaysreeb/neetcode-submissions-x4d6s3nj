class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
      result = defaultdict(list)
      for s in strs:
        count = [0] *26
        for c in s:
          count[ord(c) - ord('a')] += 1
        result[tuple(count)].append(s)
      return list(result.values())
        # result = defaultdict(list)
        # # Loop through the strs list of strings
        # for s in strs:
        #     # Creating a key variable to store sorted strings that will act as a key to the hash map
        #     key = ''.join(sorted(s))
            
        #     result[key].append(s)
        # return list(result.values())

