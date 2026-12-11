class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        m = len(s)
        n = len(t)

        if m > n:
            return False

        left = [-2] * (m + 1)
        right = [-1] * (m + 1)

        left[0] = -1

        j = 0

        # Find earliest matching positions
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1

            if j == n:
                break

            left[i + 1] = j
            j += 1

        right[m] = n
        j = n - 1

        # Find latest matching positions
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Try replacing each character
        for i in range(m):

            if left[i] == -2:
                continue

            if i != m - 1 and right[i + 1] == -1:
                continue

            if left[i] + 1 < right[i + 1]:
                return True

        return False