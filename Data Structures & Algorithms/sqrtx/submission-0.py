class Solution:
    def mySqrt(self, x: int) -> int:
        left, right = 0, x
        ans = 0
        while left <= right:
          mid = (left + right) //2
          sqrt = mid*mid
          if sqrt == x:
            return mid
          elif sqrt > x:
            right = mid - 1
          else:
            ans = mid
            left = mid +1
        return ans

        
