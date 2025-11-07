# 📱 Phone Number Formatter
#
# 1. Ask the user to enter a U.S. phone number in **any format**.
# 2. Use .strip() to remove any leading/trailing spaces.
# 3. Replace common separators (-, (, ), .) with spaces.
# 4. Use .split() to break into chunks, then .join() to merge the digits.
# 5. Check if the cleaned number has **exactly 10 digits**.
# 6. If yes, format it like this: (123) 456-7890
# 7. If not, print an error message: "Please enter exactly 10 digits."  

#method 1
# phone_numb=input(f'enter a U.S. phone number in any format')
# phone_numb=phone_numb.strip().replace(',',' ').replace('-',' ').replace('(',' ').replace(')',' ').replace('.',' ').split()
# newphone_numb=''.join(phone_numb)
# if len(newphone_numb)!=10:
#     print('incorrect pleas enter 10  umbers')
# else:
#     newstr='('+newphone_numb[0:3]+')'+' '+newphone_numb[3:6]+'-'+newphone_numb[6:10]
#     print(newstr)
# method 2
phone_numb=input(f'enter a U.S. phone number in any format')
symbol={'-','(',')','.',','}
for s in symbol:
    phone_numb=phone_numb.strip().replace(s,' ')
print(phone_numb)













