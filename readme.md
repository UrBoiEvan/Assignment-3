# Programming Assignment 3 HVLCS

Student: Evan Harden  
UFID: 27541192

## Problem
Given two strings and a character-value alphabet, find the common subsequence 
with the highest total value. Outputs the highest total value and the substring

## Structure

Main Solution:  
`src/main.py`  

Input Files:  
`data/` , `data/tests`

Chart:  
`chart/RunningTime.png`

Readme:  
`readme.md`

## To Run Program
python src/main.py data/example.in

## Assumptions
* Input data must be valid    
* Input data with missing weights can be assigned a weight of 0 for convenience building the test data set
* Python must be installed   

# Written Questions
## Question 1

![Runtime Graph](chart/RunningTime.png)
Graphed runtime of each test averaged with 3 runs per test

## Question 2  
Let dp[i][j] = highest value common subsequence of A[0..i-1] and B[0..j-1]

Base Cases:
dp[0][j] = 0 for all j
dp[i][0] = 0 for all i

Recurrence:
if A[i-1] == B[j-1]:
	  dp[i][j] = dp[i-1][j-1] + value(A[i-1])
  else:
    dp[i][j] = max(dp[i-1][j], dp[i][j-1])

For any two prefixes A[1..i] and B[1..j], if the final characters match then the
optimal value must include that match plus the optimal value of the previous 
prefixes dp[i-1][j-1]. If there is no match, the optimal subsequence must be
within A[1..i-1],B[1..j], or A[1..i], B[1..j-1]. Taking the maximum at each subproblem
guarantees the maximum value is stored in dp[n][m]

## Question 3
for i from 0 to len(A):  
    for j from 0 to len(B):  
        if i == 0 or j == 0:  
            dp[i][j] = 0  
        elif A[i-1] == B[j-1]:  
            dp[i][j] = dp[i-1][j-1] + value(A[i-1])  
        else:  
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])  
Run time is O(n × m) where n = len(A) and m = len(B)