# ------------------------------------------------------------------
# 조건부 표현식 : 코드라인 줄임
# - 문법 : 참일때 실행 코드 if 조건식 else 거짓일때 실행코드
# ------------------------------------------------------------------
# 입력받은 숫자 홀수 / 짝수 판별
num = input("num: ")
print(f'{num} is odd') if int(num)%2 else print(f'{num} is even') 

result = 'odd' if int(num)%2 else 'even'
print(f'{num} is {result}') 
# num = input("num: ")
# if num%2:
#     print(f'{num} is odd')
# else:
#     print(f'{num} is even')   