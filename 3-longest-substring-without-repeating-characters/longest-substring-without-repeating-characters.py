class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        left=0
        seen=set()
        maxx=0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
                
            seen.add(s[right])
            maxx=max(
                maxx, right-left+1
            )
        return maxx




        