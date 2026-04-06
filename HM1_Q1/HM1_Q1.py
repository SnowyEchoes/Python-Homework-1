
def InToAr_Converter (num):
    a = 0

    #L = num

    for i in num:
        if i == '٠':
            num[a] = '0'

        if i == '١':
            num[a] = '1'

        if i == '٢':
            num[a] = '2'

        if i == '٣':
            num[a] = '3'

        if i == '٤':
            num[a] = '4'

        if i == '٥':
            num[a] = '5'

        if i == '٦':
            num[a] = '6'

        if i == '٧':
            num[a] = '7'

        if i == '٨':
            num[a] = '8'

        if i == '٩':
            num[a] = '9'

        a = a + 1
    
    return ''.join(num)

while True:
   x = input("Enter a number, or 'exit' to leave: ")
   
   if x.lower() == 'exit':
       break
   x = list(x)

  
   
   print(InToAr_Converter(x))
   
   print("")


