class Solution:
    def pattern6(self, n):
        for i in range(n,0,-1):
            for j in range(1,i+1):
              print(f"{j}", end="")
            print()

if __name__=="__main__":
 

 sol=Solution()
 
 sol.pattern6(4)