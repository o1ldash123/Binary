# Goal : input by user 
# while loop for dividing numbers#
# change the number value by dividin
print('Binary')
num = int(input('enter a number you choose to make binary :--'))
t = num
rem = ''
remLen = 0
while t > 0 :
   remLen += 1 
   rem += str(int(t % 2))
   t = int(t/2)
print(rem[::-1])  


  

      

   
  
   
  
