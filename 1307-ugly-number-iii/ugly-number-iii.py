class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab=math.lcm(a,b)
        bc=math.lcm(b,c)
        ac=math.lcm(a,c)
        abc=math.lcm(ab,c)

        def count(x):
            return (x//a + x//b + x//c -x//ab -x//bc -x//ac + x//abc)
        low=1
        high=min(a,b,c)*n

        while low< high:
            mid=(low+high)//2

            if count(mid)>=n:
                high=mid
            else:
                low=mid+1
        return low                