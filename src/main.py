import sys

def parse_input(filename):
    with open(filename, 'r') as f:
        data = f.read().split()
    
    idx = 0
    k = int(data[idx]); idx += 1
    values = {}
    for _ in range(k):
        char = data[idx]; idx += 1
        val = int(data[idx]); idx += 1
        values[char] = val
        
    A = data[idx]; idx += 1
    B = data[idx]; idx += 1
    
    return values, A, B
  
def reconstruct(dp, A, B, values):
    result = []
    i, j = len(A), len(B)
    
    while i > 0 and j > 0:
        if A[i-1] == B[j-1]:
            result.append(A[i-1])
            i -= 1; j -= 1
        elif dp[i-1][j] >= dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    
    return ''.join(reversed(result))

def main():
    if len(sys.argv) < 2:
        print("Usage: python src/main.py data/example.in")
        return

    values, A, B = parse_input(sys.argv[1])

    print("Alphabet:", values)
    print("A:", A)
    print("B:", B)

    # build table
    n, m = len(A), len(B)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if A[i-1] == B[j-1]:
                dp[i][j] = dp[i-1][j-1] + values.get(A[i-1], 0)
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    print("Max val", dp[n][m])
    subseq = reconstruct(dp, A, B, values)
    print(dp[n][m])
    print(subseq)

if __name__ == "__main__":
    main()