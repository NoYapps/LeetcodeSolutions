#Max Time Complexity: O(n) loop is examining all characters in s
#Space compleity: O(k), number of unique characters
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        start, m = 0, 0
        substring = set()

        for element in s:
            while element in substring:
                 substring.remove(s[start])
                 start += 1 
            substring.add(element)
            m = max(m, len(substring))
        
        return m
                    

if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))
    print(s.lengthOfLongestSubstring("bbbbb"))
    print(s.lengthOfLongestSubstring("pwwkew"))