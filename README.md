# Longest Palindromic Subsequence

## Problem Definition

The **Longest Palindromic Subsequence (LPS)** problem asks us to find the length of the longest subsequence in a given string that is a palindrome.

A **subsequence** is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements. A **palindrome** is a string that reads the same forward and backward.

**Key Points:**

- We don't need to use consecutive characters
- Order must be maintained
- We want to find the maximum length possible

**Example:**

- Input: "bbbab"
- One possible subsequence: "bbbb" (palindrome of length 4)
- Another subsequence: "bab" (palindrome of length 3)
- Longest palindromic subsequence has length 4

## Approach

The optimal solution uses **Dynamic Programming**. The idea is to build a 2D table where `dp[i][j]` represents the length of the longest palindromic subsequence in the substring from index `i` to index `j`.

**Algorithm Steps:**

1. Create a 2D DP table of size n × n (where n is the string length)
2. Initialize diagonal elements to 1 (single characters are palindromes)
3. Fill the table by considering substrings of increasing length
4. For each substring, if characters at both ends match, add 2 to the result of the inner substring
5. If they don't match, take the maximum of excluding either end

**Recurrence Relation:**

```
If s[i] == s[j]:
    dp[i][j] = dp[i+1][j-1] + 2
    
Otherwise:
    dp[i][j] = max(dp[i+1][j], dp[i][j-1])
```

**Base Case:**

- `dp[i][i] = 1` (single character is a palindrome of length 1)

## Python Code

```python
def longestPalindromeSubseq(s: str) -> int:
    """
    Find the length of the longest palindromic subsequence
    
    Args:
        s: Input string
    
    Returns:
        Length of the longest palindromic subsequence
    """
    n = len(s)
    
    # Create a 2D DP table
    dp = [[0] * n for _ in range(n)]
    
    # Every single character is a palindrome of length 1
    for i in range(n):
        dp[i][i] = 1
    
    # Build the table for substrings of length 2 to n
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            
            if s[i] == s[j]:
                # Characters match: add 2 to inner substring
                if length == 2:
                    dp[i][j] = 2
                else:
                    dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                # Characters don't match: take max of two options
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    
    # The answer is in the top-right corner
    return dp[0][n - 1]


# Example usage
if __name__ == "__main__":
    test_string = "bbbab"
    result = longestPalindromeSubseq(test_string)
    print(f"Input: {test_string}")
    print(f"Longest Palindromic Subsequence Length: {result}")
```

## Example

### Example 1:

**Input:** s = "bbbab"

**Output:** 4

**Explanation:** The longest palindromic subsequence is "bbbb"

### Example 2:

**Input:** s = "cbbd"

**Output:** 2

**Explanation:** The longest palindromic subsequence is "bb"

### Example 3:

**Input:** s = "abcda"

**Output:** 3
**Explanation:** The longest palindromic subsequence is "aca" or "ada"

### Step-by-step walkthrough for "bbbab":

1. Initialize: Each character has LPS = 1
2. Consider length 2: "bb" → 2, "bb" → 2, "ba" → 1, "ab" → 1
3. Consider length 3: "bbb" → 3, "bba" → 2, "bab" → 3
4. Consider length 4: "bbba" → 3, "bbab" → 3
5. Consider length 5: "bbbab" → 4 (full string)

**DP Table for "bbbab":**

|   | b | b | b | a | b  |
|--:|---|---|---|---|----|
| b | 1 | 2 | 3 | 3 | 4  |
| b |   | 1 | 2 | 2 | 3  |
| b |   |   | 1 | 1 | 3  |
| a |   |   |   | 1 | 1  |
| b |   |   |   |   | 1  |

## Speed and Memory (Big O)

### Time Complexity: O(n²)

- We fill an n × n table
- Each cell requires constant time to compute
- Total operations: approximately n²/2
- Where n is the length of the input string

### Space Complexity: O(n²)

- We use a 2D DP table of size n × n
- Each cell stores an integer value
- Can be optimized to O(n) using space optimization techniques (only keeping track of current and previous row)

### Performance Notes:

- This approach is efficient for strings up to length ~1000-5000
- For very large strings, consider space-optimized versions
- Alternative approach: Use recursion with memoization (same complexity)
