# ------------------------------------------------------------------
# 조건부 표현식 : 코드라인 줄임
# - 문법 : 참일때 실행 코드 if 조건식 else 거짓일때 실행코드
# ------------------------------------------------------------------
# 양수/음수/0

num = input("num: ")
print(f'{num} is P') if int(num) > 0 else print(f'{num} is N') if int(num) < 0 else print(f'{num} is Z')

result = 'P' if int(num) > 0 else 'N' if int(num) < 0 else 'Z'
#            -- (1) --                          
#     T                      F
#                                       -- (2) --
#                                 T                       F     
print(f'{num} is {result}')   