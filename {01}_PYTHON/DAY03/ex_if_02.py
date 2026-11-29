# ------------------------------------------------------------------
# 중첩 조건문 : 조건문 안에 조건문
# - 단순 조건문, 다중 조건문, 중첩 조건문  
# ------------------------------------------------------------------
# 덧셈만 가능한 계산기
num1 = input("num1 : ")
num2 = input("num2 : ")
# num1, num2 입력 값 여부 검사

if len(num1) > 0 and len(num2) > 0 :
    print("ok")

    if num1.isdecimal() and num2.isdecimal():
        num1 = int(num1)
        num2 = int(num2)
        print(f'{num1} + {num2} = {num1 + num2}')            
    else:
        print("숫자만 입력 가능합니다")
else:
    print("입력값 누락")    