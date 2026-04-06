import sys

import sys

def main():
    # validate
    if len(sys.argv) < 2:
        print("Usage: python src/main.py data/example.in")
        return
        
    filename = sys.argv[1]

    with open(filename, 'r') as f:
        data = f.read().split()
        
    idx = 0
    
    # Read data
    k = int(data[idx]); idx += 1
    values = {}
    for _ in range(k):
        char = data[idx]; idx += 1
        val = int(data[idx]); idx += 1
        values[char] = val
        
    A = data[idx]; idx += 1
    B = data[idx]; idx += 1
    
    # print verify parsing and weights
    print("Alphabet:", values)
    print("A:", A)
    print("B:", B)

if __name__ == "__main__":
    main()