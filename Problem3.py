#Max Time Complexity: O(n) loop is examining all characters in s
#Space compleity: O(k), number of unique characters
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        start, max = 0, 0
        arr = list(s) #convert the word into an array of characters
        substring = set()

        for i in range(len(arr)):
            if arr[i] not in substring: #checks if repeating character
                substring.add(arr[i])
                if len(substring) > max: #update if substring is larger
                     max = len(substring)
            else:
                sub_start = start
                for element in arr[sub_start:(i+1)]: #remove characters before duplicate
                        start += 1
                        if element == arr[i]:
                            break
                        substring.remove(element)

            print(f"i: {i}, element: {arr[i]}, set: {substring}, max: {max}, arr: {arr[start:(i+1)]}")
        
        return max
                    

if __name__ == "__main__":
    s = Solution()
    print(s.lengthOfLongestSubstring("abcabcbb"))
    print(s.lengthOfLongestSubstring("bbbbb"))
    print(s.lengthOfLongestSubstring("pwwkew"))