"""
1. 이름을매개변수로받아'안녕하세요, ○○님' 
을출력하는함수greet 를 만들고, 입력받은 이
름으로호출하세요
"""
def greet(name):
    
    print(f'안녕하세요{name}님')  
name = input("name: ")
greet(name)  
## --------------------------------------------------------
"""
2. 두수를받아더큰수를반환하는함수bigger 
를만드세요. (max 함수 없이)  정수 두 개를 한
줄로입력받아결과를출력하세요
"""
def bigger(num1, num2):
    
    return num1 if num1 > num2 else num2
num1, num2 = map(int, input('정수 두 개: ').split())
print(f'큰 수: {bigger(num1, num2)}')   
## --------------------------------------------------------
""" 
3. 정수를받아 짝수이면True, 아니면 False 를 반
환하는함수is_even 을 만드세요. 입력받은 정
수들을하나씩검사해'4: 짝수' 형식으로출력
하세요.
""" 
def is_even(num):

    return num % 2 ==0

nums = list(map(int, input('정수들: ').split()))

for num in nums:
    result = 'True' if is_even(num) else 'False' # is_even(num)이 참이면 '짝수', 아니면 '홀수'
    print(f'{num}: {result}')
## --------------------------------------------------------
"""
4. 숫자리스트를받아합계와평균을함께반환하
는함수stats 를 만드세요. 반환값을 변수 두 개
로나누어받아출력하세요
"""
def stats(nums):
    nums_sum = sum(nums)
    nums_avg = nums_sum/len(nums)
    return nums_sum, nums_avg


nums = list(map(int, input('정수들: ').split()))    
total, average = stats(nums)  # 반환된 두 값을 언패킹
print(f'합계: {total}, 평균: {average:.1f}')
## -------------------------------------------------------
"""
5. 밑과지수를받아거듭제곱을반환하는함수
power 를 만드세요. 지수를 생략하면 2 로 계산합
니다. 입력받은 수의제곱과세제곱을출력하세요
"""
def power(base, exponent = 2):
    return base**exponent


num = int(input('정수: '))
print(f'제곱: {power(num)}')
print(f'세제곱: {power(num, 3)}')


## -------------------------------------------------------
"""
6. 숫자를몇개든받아평균을반환하는함수
average 를 만드세요. (*args 사용)  인자가 없으면
0 을 반환합니다. 입력받은 정수들을풀어서넘긴
결과와, 인자 없이호출한결과를출력하세요
"""
def average(*args):
    return sum(args)/len(args) if args else 0
nums = list(map(int, input('정수들: ').split()))
print(f'평균: {average(*nums)}')  # nums를 *로 풀어서 전달
print(f'인자 없음: {average()}')