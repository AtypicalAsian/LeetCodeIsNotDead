from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def num_of_ugly_below(val):
            return (val // a) + (val // b) + (val // c) - (val // lcm_ab) - (val // lcm_bc) - (val // lcm_ca) + (val // lcm_abc)
        
        def get_lcm(*vals):
            res = vals[0]
            for i in range(1, len(vals)):
                res = res * vals[i] // gcd(res, vals[i])
            return res
        
        lcm_ab, lcm_bc, lcm_ca, lcm_abc = get_lcm(a, b), get_lcm(b, c), get_lcm(c, a), get_lcm(a, b, c)
        l, r = 1, min(a, b, c) * n
        while l < r:
            mid = (l + r) // 2
            if num_of_ugly_below(mid) < n:
                l = mid + 1
            else:
                r = mid
        return l