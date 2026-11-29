## ------------------------------------------------------------------
## 제어문 - 반복문 (1) While
## - 반복의 조건식이 True일때 반복
## - 반복을 멈추는 조건/값 반드시 필요
## - 형식 : while 조건식:
##         ----실행코드
## ------------------------------------------------------------------
## Good 문자열 데이터에서 각 코드값 출력
word = 'Good'

# 코드값 반환 내장함수 : ord(문자1개)
# print(f'word[0] -> {ord(word[0])}')
# print(f'word[1] -> {ord(word[1])}')
# print(f'word[2] -> {ord(word[2])}')
# print(f'word[3] -> {ord(word[3])}')

## 반복문 while 
idx = 0
limit = len(word)
while idx < limit:
    print(f'word[idx] -> {ord(word[idx])}')
    idx = idx + 1

word = 'Apple'

idx = 0
limit = len(word)
while idx < limit:
    print(f'word[idx] -> {ord(word[idx])}')
    idx = idx + 1
