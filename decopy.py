import copy
a=[[1,2],[3,4],[5,6]]
b=copy.deepcopy(a)
b[1][1]="hello"
print(a)#1,2,3,4,5,6
print(b)#1,2,"hello",4,5,6