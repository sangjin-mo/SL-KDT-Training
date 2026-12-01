## -------------------------------------------------------------------
## 람다 함수의 다양한 사용법 -> 1줄 함수 이름이 없는 익명 함수
## 재사용이 필요하지 않지만, 문법상 함수를 사용해야하는 경우
## 한번 사용하고 버리는 용도
## 문법 : lambda 매개변수1, 2, .... : 1줄 코드
## 반환값 : 코드 실행 결과
## -------------------------------------------------------------------
## 예제1) 문자열 숫자 리스트에서 모든 원소를 정수로 형변환
## -------------------------------------------------------------------
nums = "1 2 3 4 5 6 7".split()
print("nums => ", nums)

# - 방법1) for 반복문 + 원소 저장
nums = "1 2 3 4 5 6 7".split()
for idx, num in enumerate(nums):
    nums[idx] = int(num)
print("nums => ", nums)
# - 방법2) ListComprehension
nums = "1 2 3 4 5 6 7".split()
nums = [int(num) for num in nums]
print("nums => ", nums)
# - 방법3) map 내장함수 : map(함수이름, iterable객체)
#                       원소를 하나씩 빼서 함수적용한 값을 저장 => map object
#                       원하는 타입으로 형변환 필요 
nums = "1 2 3 4 5 6 7".split()
nums = list( map(int, nums))
print(nums)

## -------------------------------------------------------------------
## 예제2) 정수 리스트에서 원소값에 10곱한 값을 저장하는 새로운 리스트
## -------------------------------------------------------------------
nums = [1,3,5]
nums2 = []
# - 방법1) for 반복문 + 저장
for num in nums:
    nums2.append (num * 10)

# - 방법2) List Comprehension
num2 = [num*10 for num in nums]

# - 방법3) map 
def calc(num):
    return num * 10

nums2 = list(map(calc, nums))
print(nums2)

nums2 = list(map(lambda num:num*10, nums))
print(nums2)