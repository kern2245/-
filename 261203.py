##number = 1357
##tmp = number

##tmp %= 10
##print(tmp)
##number //= 10

##tmp = number
##tmp %= 10
##print(tmp)
##number //= 10

##tmp = number
##tmp %= 10
##print(tmp)
##number //= 10

##tmp = number
##tmp %= 10
##print(tmp) 

##n1,n2,n3,n4,n5 = input('숫자 5개를 입력하세요 : ').split()
##engraft = ((int(n1) + int(n2) + int(n3) + int(n4) + int(n5)) / int(5))
##print(f'{engraft:.3f}')

##m1,m2 = input('문자열을 입력해주세요 : ').split()

##x = m1[0].upper()
##x += m1[1:]

##h = m2[0].upper()
##h += m2[1:]
##engraft = f'{x} {h}'
##print(engraft)
##a = 10
##b = 20
##a == b
##a != 5.6
##'30000' == '30000'
##'B' != 'P'
##num1 = float(input('첫 번째 숫자 입력 : '))
##num2 = float(input('두 번째 숫자 입력 : '))

##print(f'num1 > num2 = {num1 > num2}')
##print(f'num1 < num2 = {num1 < num2}')
##num1 = float(input('첫 번째 숫자 입력 : '))
##num2 = float(input('두 번째 숫자 입력 : '))
##num3 = float(input('셋 번째 숫자 입력 : '))

##ascending = num1 < num2 < num3
##descending = num1 > num3 > num3

##print(type(ascending),type(descending))
##print(f'num1<num2,num3 = {ascending}')
##print(f'num1>num2>num3 = {descending}')

##num1 = int(input('숫자를 입력해주세요 : '))
##print(f'{100 > num1}') 

##num = int(input('숫자를 입력해주세요 : '))
##print(f'{30 < num < 60}')

##num1 = int(input('첫 번째 숫자 입력 : '))
##num2 = int(input('두 번째 숫자 입력 : '))

##print(f'둘 다 양수? = {num1 > 0 and num2 > 0}')
##print(f'하나라도 양수? = {num1 > 0 or num2 > 0}')

##print(f'num1은 0인가? = {not num1}')
##print(f'num2은 0인가? = {not num2}')

num1 = int(input('첫 번째 숫자 입력 : '))
num2 = int(input('두 번째 숫자 입력 : '))

print(f'''둘 다 0이 아니고 곱하면 양수인가?
={num1 ! = 0 and num2 ! = 0 and num1*num2 > 0}''')

