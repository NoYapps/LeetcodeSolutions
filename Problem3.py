#Max Time Complexity: O(n^2) outer and inner loops are examining all characters
#Space compleity: O(k), number of unique characters
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        max = 0

        arr = list(s) #convert the word into an array of characters

        for i in range(len(arr)):
            substring = set()
            for element in arr[i:]:
                if element not in substring: #checks if repeating character
                    substring.add(element)
                    if len(substring) > max:
                        max = len(substring)
                else:
                    break
                print(f"i: {i}, element: {element}, set: {substring}, max: {max}")

        return max
                    
                


if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))
    print(s.lengthOfLongestSubstring("bbbbb"))
    print(s.lengthOfLongestSubstring("pwwkew"))