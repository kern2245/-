##price = int(input('물건의 가격을 입력하세요 : '))
##change = 1000 - price
##c500 = change // 500
##change = change % 500
##c100 = change // 100
##change = change % 100
##c50 = change // 50
##change = change % 50
##c10 = change // 10
##print(f'500원 {c500}')
##print(f'100원 {c100}')
##print(f'50원 {c50}')
##print(f'10원 {c10}')
number = int(input('다섯 자리 숫자를 입력합니다 : '))

n1 = number % 10
number = number // 10
n10 = number % 10
number = number // 10
n100 = number % 10
number = number // 10
n1000 = number % 10
number = number // 10
n10000 = number % 10
print(f'만의 자리 : {n10000}')
print(f'천의 자리 : {n1000}')
print(f'백의 자리 : {n100}')
print(f'십의 자리 : {n10}')
print(f'일의 자리 : {n1}')
