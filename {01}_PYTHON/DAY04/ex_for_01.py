## ------------------------------------------------------------------
## 제어문 - 반복문 (2) for
## - 반복의 횟수가 정해진 경우 사용
## - 처음부터 마지막 원소 꺼내서 변수에 복사
## - 형식 : for 변수명 in iterable 객체:
##         ----반복 코드
## - 특징 : 내부 반복자(iterator) 존재 - 1개씩 꺼냄
## ------------------------------------------------------------------
## 단순 반복하고 싶은 코드 존재
## 5번만 실행
## ------------------------------------------------------------------
# __iter__ => 반복자 => Iterable type
## ------------------------------------------------------------------
## range : counting
for _ in range(5):
    print("Good day")

for cnt in range(5):
    print("Good day"*cnt)

## ------------------------------------------------------------------
## 컨테이너 타입에서 원소/요소 읽기 
## ------------------------------------------------------------------
msg = 'Good Luck'
for m in msg: print(m)

values = [1,2,3,4,5,6,7]
for v in values: print(v)

length = len(values)
for idx in range(length):
    print(f'{idx} => {values[idx]}' )

personDict = {'name' : '홍길동', 'age' : 100, 'job' : '의적'}
for p in personDict:
    print(p, personDict[p]) # key만 출력함 

for k, v in personDict.items():
    print(k, v)    