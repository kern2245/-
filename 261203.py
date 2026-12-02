##engraft = 1357

##tmp = engraft
##tmp %= 10
##print(tmp)
##engraft //= 10

##tmp = engraft
##tmp %= 10
##print(tmp)
##engraft //= 10

##tmp = engraft
##tmp %= 10
##print(tmp)
##engraft //= 10

##tmp = engraft
##print(tmp)
##tmp %= 10
##m1,m2,m3,m4,m5 = input('숫자를 입력하세요 : ').split()
##m = ((int(m1) + int(m2) + int(m3) + int(m4) + int(m5) ) / int(5))
##print(f'{m:.3f}')
message = input('문자열을 입력해주세요 : ')
words = message.split()

result = ''
for w in words:
    result += w[0].upper() + w[1:] + ' '

print(result.strip())
