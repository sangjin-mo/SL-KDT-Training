## ------------------------------------------------------------------
## 제어문 - 반복문 (2) for
## - 반복의 횟수가 정해진 경우 사용
## - 처음부터 마지막 원소 꺼내서 변수에 복사
## - 형식 : for 변수명 in iterable 객체:
##         ----반복 코드
## - 특징 : 내부 반복자(iterator) 존재 - 1개씩 꺼냄
## ------------------------------------------------------------------
## 5단 출력 5 * 1 = 5 ~ 5 * 9 = 45 range(1,10)
## ------------------------------------------------------------------

# dan = 5
# for num in range(1, 10):
#     print(f'{dan} * {num} = {dan * num}')

## ------------------------------------------------------------------
## 2 ~ 9 단
## num : 1 ~ 9 range(1,10) / dan : 2 ~ 9 range(2,10)
## ------------------------------------------------------------------    

# for dan in range(2, 10):
#     print(f'===={dan}단====')

#     for num in range(1, 10):
#         print(f'{dan} * {num} = {dan * num}')

## 가로 이동 2 ~ 9 
for dan in range(2, 10):
    print(f'{dan}단', end='\n' if dan == 9 else '\t\t')


for num in range(1, 10):
    print('\n')
    for dan in range(2, 10):
        print(f'{dan} * {num} = {dan * num}', end = '\t' if dan == 9 else '\t')

print()        

## ------------------------------------------------------------------
## 2 ~ 5 단 2 3 4 5
## 6 ~ 9 단 6 7 8 9
## num : 1 ~ 9 range(1,10) / dan : 2 ~ 9 range(2,10)
## ------------------------------------------------------------------          
for dan in range(2, 6):
    print(f'{dan}단', end='\n' if dan == 5 else '\t\t')

for num in range(1, 10):
    print('\n')
    for dan in range(2, 6):
        print(f'{dan} x {num} = {dan * num}', end = '\n' if dan == 5 else '\t')     

print()

for dan in range(6, 10):
    print(f'{dan}단', end='\n' if dan == 9 else '\t\t')

for num in range(1, 10):
    print('\n')
    for dan in range(6, 10):
        print(f'{dan} x {num} = {dan * num}', end = '\n' if dan == 9 else '\t')            
        