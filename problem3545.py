class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        
        for element in s:
            freq_index = ord(element) - ord('a')
            freq[freq_index] += 1

        by_order = sorted(freq)
        empty = by_order.count(0)

        unique = 26 - empty 
        if unique > k: 
            total = sum(by_order[empty :(empty + (unique - k))])
            return total
        
        return 0

if __name__ == "__main__":
    s = Solution()
    print(s.minDeletion("abc", 2))
    print(s.minDeletion("aabb", 2))
    print(s.minDeletion("yyyzz", 1))