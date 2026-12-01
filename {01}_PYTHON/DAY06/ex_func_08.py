## -------------------------------------------------------------------
## 람다 함수의 다양한 사용법 -> 1줄 함수 이름이 없는 익명 함수
## 재사용이 필요하지 않지만, 문법상 함수를 사용해야하는 경우
## 한번 사용하고 버리는 용도
## 문법 : lambda 매개변수1, 2, .... : 1줄 코드
## 반환값 : 코드 실행 결과
## -------------------------------------------------------------------
## 예제1) 2개 정수 덧셈
def add(num1, num2):
    return num1 + num2
print(add(3,5))
print((lambda num1, num2 : num1 + num2)(3,5))
## 예제2) 문자열 원소를 가지는 리스트 정렬
words = ["banana", "Kiwi", "apple", "fig"]
## 내장함수 정렬
print("[기본 알파벳 순서대로 오름정렬]", sorted(words) )
## 대소문자 상관없이 abc
for idx, word in enumerate(words):
    words[idx] = word.lower()

words = [word.upper () for word in words]

print("[기본 알파벳 순서대로 오름정렬]", sorted(words) )

## - key 매개변수 활용 사용자가 원하는 정렬 순서 설정
words = ["banana", "Kiwi", "apple", "fig"]
print("[기본 알파벳 순서대로 오름정렬]", sorted(words, key = lambda w:w.lower()) )
# 예제3) dict 타입 => 정렬/최대/최소 : 항상 key 기준 --- value 기준
std_dict={'홍길동' : 67, '김유신': 81, '이순신':70}

print('dict key 기준')
print('Dict 정렬  => ', sorted(std_dict))
print('max 최대값 => ', max(std_dict))
print('min 최소값 => ', min(std_dict))

print('dict value 기준')
print('Dict 정렬  => ', sorted(std_dict.items(), key = lambda item:item[1]))
print('max 최대값 => ', max(std_dict.items(), key = lambda item:item[1]) )
print('min 최소값 => ', min(std_dict.items(), key = lambda item:item[1]))