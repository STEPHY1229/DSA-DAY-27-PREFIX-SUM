#                               PREFIX SUM:

'''PRECOMPUTING CUMILATIVE SUM OF DATA TO ANSWER RANGE SUM QUERIES WORK VERY EFFECTIVELY
   WORK FROM LEFT TO RIGHT
   TC-O(n), SC-O(1)'''

# FOLLOW NOTES



# write a code to perform PREFIX-SUM on a given user defined data and find the query range sum
# write a code to perform PREFIX-SUM on a given user defined data and find the frequency of query range sum



# write a code to perform PREFIX-SUM on a given user defined data and find the query range sum
# (like slicing, range)

'''n=int(input("Enter the Size of Data:"))
arr=list(map(int,input("Enter Elements:").split()))
prefix=[0]*n 
prefix[0]=arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print("Prefix-Sum Data:",prefix)
start_index=int(input("Enter Starting Index:"))
end_index=int(input("Enter Ending Index:"))
if start_index==0:
    print("Sum:",prefix[end_index])# again calling
else:
    print("Sum:",prefix[end_index]-prefix[start_index-1])'''
    
    
# write a code to perform PREFIX-SUM on a given user defined data and find the frequency of 
# query range sum

'''n=int(input("Enter the Size of Data:"))
arr=list(map(int,input("Enter Elements:").split()))
prefix=[0]*n 
prefix[0]=arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print("Prefix-Sum Data:",prefix)
query=int(input("Enter No.Of Queries:"))
for _ in range(query):
    start_index,end_index=map(int,input("Enter start_index end_index:").split())
    if start_index==0:
        print("Sum:",prefix[end_index]) # again calling
    else:
        print("Sum:",prefix[end_index]-prefix[start_index-1])'''
        
        
# INTERVIEW QUSETIONS: 

# 1. for each query(start(l),end(r)) count the array even numbers with prefix-sum
'''6
   5 2  8 1 3 7
   
   r1= 0-5
   r2= 1-3
'''

'''n=int(input("Enter the Size of Data:"))
arr=list(map(int,input("Enter Elements:").split()))
prefix=[0]*n 
prefix[0]=1 if arr[0]%2==0 else 0
for i in range(1,n):
    prefix[i]=prefix[i-1]+(1 if arr[i]%2==0 else 0)
print("Prefix-Sum Data:",prefix)
query=int(input("Enter No.Of Queries:"))
for _ in range(query):
    start_index,end_index=map(int,input("Enter start_index end_index:").split())
    if start_index==0:
        print("Sum:",prefix[end_index]) # again calling
    else:
        print("Sum:",prefix[end_index]-prefix[start_index-1])'''


# 2. count number of subarrays equals to k, here sum must be equal to k
''' n=5
    arr= 1,2,3,2,1
    k=3
    o/p= 2'''
    
n=int(input("Enter the Size of Data:"))
arr=list(map(int,input("Enter Elements:").split()))
key=int(input("Enter Key Value:"))
count=0
prefix=[0]*n
prefix[0]=(count:=count+1 if arr[0]%2==0 else 0)
for i in range(1,n):
    prefix[i]=prefix[i-1]+(count:=count+1 if arr[i]+arr[i-1]==key else 0)#+arr[i]
    #if arr[i]+arr[i-1]==key:
        #count+=1
print("Prefix-Sum Data:",prefix)
print("Count Data:",count+1)