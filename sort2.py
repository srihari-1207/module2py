b=[1,6,5,3,9,7,8,2,4] 
b.sort(reverse=True)  #it will sort the list in descending order
print(b) #[9, 8, 7, 6, 5, 4, 3, 2, 1]


a=['manoj', 'suresh', 'rameshaa',] 
a.sort(key=len) #it will sort the list in ascending order according to the length of the string 
print(a) #['manoj', 'suresh', 'rameshaa']


a=['manoj', 'suresh', 'rameshaa',] 
a.sort(key=len,reverse=True) #it will sort the list in descending order according to the length of the string
print(a) #['rameshaa', 'suresh', 'manoj']