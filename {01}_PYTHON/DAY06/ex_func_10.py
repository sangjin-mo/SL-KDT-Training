## -------------------------------------------------------------------
## 내장함수 filter(함수이름, iterable) :
## -> 원소를 1개 꺼내서 함수 실행 후 결과가 True인 것만 저장
## -> 반환값 filter object => 필요 시 형변환 필요
## -------------------------------------------------------------------
## -------------------------------------------------------------------
## 예제1) 원소 값이 짝수인것만 저장한 새로운 리스트 
## -------------------------------------------------------------------
nums = [1,2,3,4,5]
nums2 = []
# - 방법1) for 반복문 + 저장
for num in nums:
    if not num%2:
        nums2.append (num)

# - 방법2) List Comprehension
num2 = [num*10 for num in nums if not num%2]

# - 방법3) filter - 원소마다 함수 실행후 결과 True인 원소만 저장한다
def is_even(num):
    return not num % 2

nums2 = list(filter(is_even, nums))
print(nums2)

nums2 = list(filter(lambda num:not num%2, nums))
print(nums2)