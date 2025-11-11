def longest_palindromic_subsequence(s: str) -> int:
    n = len(s)
    if n == 0:
        return 0

    dp = [[0] * n for _ in range(n)]

    for i in range(n):
        dp[i][i] = 1

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = 2 + (dp[i + 1][j - 1] if length > 2 else 0)
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

    return dp[0][n - 1]


# Examples
print(longest_palindromic_subsequence("bbbab"))   # 4 ("bbbb")
print(longest_palindromic_subsequence("cbbd"))    # 2 ("bb")
print(longest_palindromic_subsequence("agbdba"))  # 5 ("abdba")
print(longest_palindromic_subsequence("a"))       # 1 ("a")
print(longest_palindromic_subsequence(""))        # 0 (пустая строка)
