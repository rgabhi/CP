import sys

# Use fast I/O to handle input correctly
def solve():
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return

    iterator = iter(data)
    try:
        t = int(next(iterator))
    except StopIteration:
        return

    results = []

    for _ in range(t):
        n = int(next(iterator))
        s = next(iterator)

        # 1. Precompute Suffix Counts correctly
        # suff_open[i] stores count of '(' in s[i:]
        # suff_close[i] stores count of ')' in s[i:]
        suff_open = [0] * (n + 1)
        suff_close = [0] * (n + 1)

        # Fill from right to left
        for i in range(n - 1, -1, -1):
            suff_open[i] = suff_open[i+1]
            suff_close[i] = suff_close[i+1]
            if s[i] == '(':
                suff_open[i] += 1
            else:
                suff_close[i] += 1

        val = 0  # Current balance of the prefix
        max_len = -1 # Default to -1 as per problem statement

        for i in range(n - 1):
            if s[i] == '(':
                val += 1
            else:
                # s[i] is ')'. Attempt deviation to '('
                
                # Check feasibility:
                # 1. Need a '(' available in suffix to swap
                has_o = (suff_open[i + 1] > 0)
                
                # 2. Need enough ')' in suffix to close the NEW balance
                # New balance would be (val + 1).
                needed_close = val + 1
                can_c = (suff_close[i + 1] >= needed_close)

                if has_o and can_c:
                    l_pre = i          # Length of prefix
                    l_dev = 1          # The swapped char '('
                    
                    # We use 1 '(' for swap, and 'needed_close' ')' to fix balance
                    rem_o = suff_open[i + 1] - 1
                    rem_c = suff_close[i + 1] - needed_close
                    
                    # Add as many extra () pairs as possible
                    extra = min(rem_o, rem_c)
                    
                    total_len = l_pre + l_dev + needed_close + (2 * extra)
                    if total_len > max_len:
                        max_len = total_len
                
                # IMPORTANT: For the main loop state, s[i] is ')', so balance decreases
                val -= 1
                
                # Optimization: If balance goes negative, original string prefix is invalid.
                # (Though problem guarantees valid input, so this checks strictly valid prefixes)
                if val < 0:
                    break

        results.append(str(max_len))

    print('\n'.join(results))

if __name__ == '__main__':
    solve()