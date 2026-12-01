<!-- DAY_REVIEW_START -->

# 본 수업 DAY04 — 반복문·반복자·패턴 매칭

최종 보완: 2026-11-30. 현재 폴더의 수업 코드와 대화에서 복습한 내용을 기준으로 정리했습니다.

## 학습 목표

for·while의 흐름을 따라가고 enumerate·zip을 사용하며, 중첩 반복과 match의 패턴을 이해합니다.

## 강의 문제를 반복문으로 풀기

《PYTHON_제어문》에서 While, For, 반복자, 중첩 순회를 확인하고 [누적과 중첩](ex_for_02.py), [조건 반복](ex_while_01.py), [패턴 매칭](ex_match_case_01.py)을 읽습니다. 컨테이너에서 원소를 하나씩 확인해야 하면 `for`, 종료할 시점을 입력으로 결정하면 `while`이 적합합니다.

### 문제 1 — 합계·최댓값·짝수 목록을 한 번에 구하기

입력이 `[3, 8, 5, 12, 7]`이면 합계 35, 최댓값 12, 짝수 목록 `[8, 12]`를 구합니다. 첫 원소가 있는 목록에서는 최댓값 초기값으로 그 원소를 사용하면 음수만 들어와도 올바르게 동작합니다.

~~~python
nums = [3, 8, 5, 12, 7]
total = 0
biggest = nums[0]
evens = []

for num in nums:
    total += num
    if num > biggest:
        biggest = num
    if num % 2 == 0:
        evens.append(num)

print(total, biggest, evens)
~~~

| 꺼낸 값 | 그때까지의 합 | 그때까지의 최대 | 짝수 목록 |
| --- | --- | --- | --- |
| 3 | 3 | 3 | `[]` |
| 8 | 11 | 8 | `[8]` |
| 5 | 16 | 8 | `[8]` |
| 12 | 28 | 12 | `[8, 12]` |
| 7 | 35 | 12 | `[8, 12]` |

누적값을 반복문 안에서 0으로 초기화하면 이전 결과가 지워집니다. 빈 목록까지 허용하는 문제라면 `nums[0]`을 쓰기 전에 빈 경우를 처리합니다.

### 문제 2 — 0을 받기 전까지 합계 구하기

`5 → -2 → 0`을 입력할 때 0을 만나면 `break`하고, 지금까지의 합인 3을 한 번 출력합니다. 입력 횟수를 미리 알 수 없으므로 `while True`에서 입력받고 종료 조건을 반복할 때마다 확인합니다. 이 흐름은 DAY06 성적 메뉴에서 종료 번호 `5`를 기다리는 방식으로 이어집니다.

### 문제 3 — 번호와 데이터를 함께 출력하기

이름 목록만 있다면 `enumerate(names, start=1)`로 번호를 붙일 수 있습니다. 이름과 점수가 각각 있다면 `zip(names, scores)`로 같은 위치의 값끼리 묶습니다. 이름 3개와 점수 2개를 묶으면 두 쌍만 만들어집니다. 입력 개수가 같아야 하는 문제에서는 묶기 전에 길이를 비교합니다.

**다시 풀기.** 구구단에서 가로 한 줄에 2단과 3단의 같은 곱셈 단계가 나와야 한다면 어떤 값이 바깥 반복에 와야 할까요? 곱하는 수를 바깥쪽에 두고 단을 안쪽에서 바꾸면 `2 x 1`과 `3 x 1`이 첫 줄에 나옵니다.

## 개념과 코드 따라 하기

### 누적 합계와 반복 범위

for는 iterable에서 원소를 하나씩 꺼냅니다. 횟수가 미리 정해지지 않은 iterable에도 사용할 수 있습니다.

```python
n = 5
total = 0
for num in range(1, n + 1):
    total += num
print(f'1~{n} 합계: {total}')
```

**실행 결과**

```text
1~5 합계: 15
```

### 반복 변수 대입과 리스트 원소 변경

num에 새 값을 대입해도 리스트 칸은 바뀌지 않습니다. 인덱스에 변환 결과를 저장해야 합니다.

```python
nums = ['5', '-9', '0']
for num in nums:
    num = int(num)
print(f'변경 전: {nums}')
for idx, num in enumerate(nums):
    nums[idx] = int(num)
print(f'변경 후: {nums}')
```

**실행 결과**

```text
변경 전: ['5', '-9', '0']
변경 후: [5, -9, 0]
```

### enumerate와 zip은 소비되는 반복자

한 번 끝까지 읽은 반복자는 다시 처음부터 시작하지 않습니다. 원본 리스트가 비워지는 것은 아닙니다.

```python
nums = ['5', '-9']
iterator = enumerate(nums)
print(f'{list(iterator)}')
print(f'{list(iterator)}')
print(f'{nums}')
names, jobs = ['홍', '박'], ['학생', '연구원']
print(f'{list(zip(names, jobs))}')
```

**실행 결과**

```text
[(0, '5'), (1, '-9')]
[]
['5', '-9']
[('홍', '학생'), ('박', '연구원')]
```

### 중첩 반복의 안쪽부터 끝내기

바깥 for가 한 번 진행할 때마다 안쪽 for가 전체 실행됩니다. 여기서는 2단의 세 줄 후 3단의 세 줄입니다.

```python
for dan in range(2, 4):
    print(f'---{dan}단---')
    for num in range(1, 4):
        print(f'{dan} x {num} = {dan * num}')
```

**실행 결과**

```text
---2단---
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
---3단---
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
```

### 구구단 가로 출력과 일정한 칸 너비

각 식을 문자열로 만든 후 12칸에 왼쪽 정렬합니다. 탭은 현재 위치에 따라 간격이 달라질 수 있습니다.

```python
for dan in range(2, 6):
    title = f'{dan}단'
    print(f'{title:<12}', end='')
print()
for num in range(1, 4):
    for dan in range(2, 6):
        expression = f'{dan} x {num} = {dan * num}'
        print(f'{expression:<12}', end='')
    print()
```

**실행 결과**

```text
2단          3단          4단          5단          
2 x 1 = 2   3 x 1 = 3   4 x 1 = 4   5 x 1 = 5   
2 x 2 = 4   3 x 2 = 6   4 x 2 = 8   5 x 2 = 10  
2 x 3 = 6   3 x 3 = 9   4 x 3 = 12  5 x 3 = 15
```

### while·continue·break

continue는 다음 반복으로, break는 가장 가까운 반복문 밖으로 이동합니다. while에서는 증가 위치를 확인합니다.

```python
num = 0
while num < 10:
    num += 1
    if num % 3:
        continue
    print(f'{num}')
    if num == 6:
        break
```

**실행 결과**

```text
3
6
```

### 순회 중 삭제는 복사본으로

순회하는 원본을 바로 줄이면 인덱스가 당겨져 일부 원소를 건너뛸 수 있습니다.

```python
nums = [1, 2, 2, 3, 4]
for num in nums[:]:
    if num % 2 == 0:
        nums.remove(num)
print(f'{nums}')
```

**실행 결과**

```text
[1, 3]
```

### match의 구체적인 패턴과 캡처 변수

문자열 리터럴은 값 비교이고, x·command 같은 이름은 값을 받는 변수입니다. 위에서부터 처음 맞는 패턴을 실행합니다.

```python
cmd = ['start', 'easy']
match cmd:
    case ['start']:
        print('게임 시작')
    case ['start', x]:
        print(f'게임 시작 - {x}')
    case [command]:
        print(f'{command}')
    case _:
        print('잘못된 입력')
RED = 1
color = 99
match color:
    case 96:
        print('96과 일치')
    case RED:
        print(f'캡처된 RED: {RED}')
print(f'RED => {RED}')
```

**실행 결과**

```text
게임 시작 - easy
캡처된 RED: 99
RED => 99
```

## 자주 쓰는 문법 정리

| 문법 | 역할 | 주의점 |
|---|---|---|
| `for x in xs` | 원소 순회 | x 재대입은 원본 칸 변경과 다름 |
| `enumerate(xs)` | 인덱스·원소 | 반환 객체는 반복자 |
| `zip(a, b)` | 같은 순서의 원소 결합 | 기본적으로 짧은 쪽까지 |
| `while 조건` | 조건이 참인 동안 반복 | 종료 조건 필요 |
| `break` | 반복 종료 | 가장 가까운 반복문 |
| `continue` | 다음 반복으로 | 증가·갱신 누락 주의 |
| `pass` | 아무 일도 안 함 | 다음 반복으로 이동하는 명령 아님 |
| `match/case` | 구조·값의 패턴 비교 | Python 3.10 이상 |

## 실습할 때 주의할 점

`case RED:`는 기존 RED의 값 1과 비교하지 않고 color를 RED에 대입하는 캡처 패턴입니다. 앞을 `case 99:`로 바꾸면 첫 분기에서 실행이 끝나 RED는 1로 남습니다. `case [command]`보다 종료 명령 패턴을 뒤에 두면 종료 명령도 먼저 캡처될 수 있습니다.

구구단의 줄 끝은 `end="\n" if dan == 마지막단 else "\t"`처럼 구분합니다. `print("\n")`는 문자열의 줄 바꿈과 print 기본 줄 바꿈이 함께 나옵니다. 한글 제목은 터미널 표시 폭이 영문과 달라 완전한 표 정렬에는 추가 공백 조정이 필요할 수 있습니다. `ex_while_03.py`는 증가가 두 곳에 있어 흐름이 혼동되므로 위 예제처럼 한 번씩 갱신하는 형태로 복습합니다.

숫자 맞추기의 `text.isdecimal() and 1 <= int(text) <= 100`은 왼쪽이 참일 때만 오른쪽을 평가합니다. UP/DOWN 정보를 사용해 중간값을 고르면 1~100은 최악 7회 안에 찾을 수 있습니다.

## 스스로 복습하기

- **질문:** list(iterator)를 두 번 호출하면?
  **확인:** 첫 호출이 끝까지 소비했다면 두 번째 결과는 []입니다.
- **질문:** for 안에서 num=int(num)을 쓰면 nums도 바뀌는가?
  **확인:** 아닙니다. nums[idx]=int(num)으로 저장합니다.
- **질문:** case RED를 상수 비교처럼 쓰면 되는가?
  **확인:** 아닙니다. 단순 이름은 캡처입니다. 리터럴이나 Enum 등의 점이 있는 이름으로 비교합니다.

## 작성한 코드 찾아보기

- [ex_for_01.py](ex_for_01.py)
- [ex_for_02.py](ex_for_02.py)
- [ex_for_03.py](ex_for_03.py)
- [ex_for_04.py](ex_for_04.py)
- [ex_for_05.py](ex_for_05.py)
- [ex_for_06.py](ex_for_06.py)
- [ex_if_in.py](ex_if_in.py)
- [ex_match_case_01.py](ex_match_case_01.py)
- [ex_match_case_02.py](ex_match_case_02.py)
- [ex_while_01.py](ex_while_01.py)
- [ex_while_02.py](ex_while_02.py)
- [ex_while_03.py](ex_while_03.py)

## 수업 코드 원문

원문에는 학습 중 작성한 오류나 미완성 부분이 있을 수 있습니다. 위 해설의 수정 사항과 비교하며 읽습니다. HW 파일은 포함하지 않습니다.

<details>
<summary>ex_for_01.py 원문 펼치기</summary>

```python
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
```

</details>

<details>
<summary>ex_for_02.py 원문 펼치기</summary>

```python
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
## 문자열 숫자가 저장된 리스트
## 문자열 숫자 -> 정수 변환 -> 리스트에 저장
## ------------------------------------------------------------------
nums = ['5', '-9', '0', '12', '100']
print('before',nums[0], type(nums[0]))    

## 원소 일기 반복문 => 직접 원소 변경 x
for num in nums:    # num = '5', '-9', ....., '100'
    num = int(num)  # num = 5, -1, ....., 100

## 원소 변경 => 인덱스 접근
for idx in range(len(nums)):
    nums[idx] = int(nums[idx])    

# 원소마다 인덱스와 함께 원소 재공
for idx, num in enumerate(nums):
    nums[idx] = int(nums[idx])

print('after', nums[0], type(nums[0]))
```

</details>

<details>
<summary>ex_for_03.py 원문 펼치기</summary>

```python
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
## 일회성 반복자
## ------------------------------------------------------------------
nums = ['5', '-9', '0', '12', '100']

# - nums 전용 반복자 인스턴스 생성
# - (인덱스, 원소값)
eIter = enumerate(nums) # 일회성

# - 원소 읽기
for idx, num in eIter:
    print(f'idx = {idx}, num = {num}')
# - 위에 반복문에서 반복자가 모든 원소 꺼내서 빈 상태
for idx, num in eIter:
    print(f'idx = {idx}, num = {num}')    

# - for문 동작 시 반복자 생성
for idx, num in enumerate(nums):
    print(f'idx = {idx}, num = {num}')    

## ------------------------------------------------------------------
## 내장함수 zip()
## - 같은 인덱스 원소들을 하나로 묶어주는 함수
## - zip 객체 반환 - 필요시 형변환
## ------------------------------------------------------------------    
names = ['홍', '박', '이', '김', '서']
jobs  = ['학생', '연구원', '학생', '교사', '창업자']
age   = [10, 39, 21, 48, 50]

## - iterable type: for ~ in 사용 가능
nja = zip(names, jobs, age)
# print(nja, type(nja))

# for n, j, a in nja:
#     print(n, j, a)

## => 형변환
print(list(nja))    

for n, j, a in zip(names, jobs, age):
    print(n, j, a)

## ------------------------------------------------------------------
## pass : 아무것도 하지 않는 단순 문법 처리용
## ------------------------------------------------------------------
## [요청] 점수가 80 이상이면 합격이고 나머지는 결정 못함
jumsu = 65
if jumsu>=80:
    print("합격")
else:
    pass    # 추후 결정
```

</details>

<details>
<summary>ex_for_04.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 제어문 - 반복문 (2) for
## - 반복의 횟수가 정해진 경우 사용
## - 처음부터 마지막 원소 꺼내서 변수에 복사
## - 형식 : for 변수명 in iterable 객체:
##         ----반복 코드
## - 특징 : 내부 반복자(iterator) 존재 - 1개씩 꺼냄
## ------------------------------------------------------------------
## 정수 n을 입력받아 1부터 n까지 합을 for문으로 구해 출력
## ------------------------------------------------------------------
## - (1) 입력 받기
n = input("정수 입력: ").strip()
## - (2) 입력 검사 
if len(n)>0:
## - (3) 숫자 검사 및 형변환  
    if n.isdecimal():
        n = int(n)

## - (4) 합계
        total = 0
        for num in range(1,n+1):
            total = total + num
        print(f'{1}~{n} sum : {total}')    
    else:
        print("정수만 입력")
else:
    print("입력 값이 없음")
```

</details>

<details>
<summary>ex_for_05.py 원문 펼치기</summary>

```python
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
```

</details>

<details>
<summary>ex_for_06.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 리스트에서 2의 배수 삭제
## ------------------------------------------------------------------
nums = [1, 2, 2, 3, 4]

for n in nums:      # [1, 2, 3, 4] - 2를 한번 제거
    if n%2 == 0:
        nums.remove(n)
        
print("end", nums)        

## ----------------------------------------------------------------

nums = [1, 2, 2, 3, 4]

for n in nums[:]:    # nums 리스트 복사 - 2를 두번 제거
    if n%2 == 0:
        nums.remove(n)
        
print("end", nums)
```

</details>

<details>
<summary>ex_if_in.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 제어문 - 조건문 응용
## - 조건이 여러개인 경우 논리연산자 사용
##  * 모든 조건을 만족 => AND
##  * 1개 이상 만족   => OR
## ------------------------------------------------------------------
## 신입사원 채용 : 대구 거주 / 30대 / 컴공 
## (1) 3개 조건을 모두 만족하는 사람 우선 면접 진행
# local = '경북'
# age = 31
# major = '컴공'

local, age, major = input("거주지 나이 전공 입력: ").split()
age = int(age)

if local == '대구' and (age >= 30 and age < 40) and major == '컴공' :
    print("면접 참여")
else:
    print("대구 거주, 30대, 컴퓨터 공학 전공만 지원 가능") 

## (1) 1개 이상 조건을 모두 만족하는 사람 우선 면접 진행    

if local == '대구' or (age >= 30 and age < 40) or major == '컴공' :
    print("면접 참여")
else:
    print("대구 거주, 30대, 컴퓨터 공학 전공 중 1 이상만 지원 가능") 

## ------------------------------------------------------------------
## 신입사원 채용 : 컴퓨터공학과, 전자공학과, 기계공학과 중 1

# if major == '컴퓨터공학과' or '전자공학과' or '기계공학과':
#     print('서류합격')
if major in ['컴퓨터공학과' , '전자공학과' , '기계공학과']:
    print('서류합격')
```

</details>

<details>
<summary>ex_match_case_01.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 제어문 - 조건문 응용
## - 다중 조건문을 간결하게 작정하는 문법
## - 3.10 버전부터 사용 가능
## - 형식 : match 데이터
##         ----case 패턴1:
##              ---- 실행코드
##              ---- 실행코드  
##         ----case 패턴2:
##              ---- 실행코드
##              ---- 실행코드 
##         ----case _:      <== else
##              ---- 실행코드
##              ---- 실행코드 
## ------------------------------------------------------------------
## 게임에서 사용자의 명령어 입력에 따른 동작 처리
cmd = input("명령어 입력(조건 : 영어): ").lower() # cmd.upper()

if cmd == 'start':
    print('게임 시작')
elif cmd in ['stop', 'x', 'quit']:
    print('게임 종료')
else:
    print('잘못된 입력')        

match cmd:
    case 'start':
        print('게임 시작')
    case 'stop'|'x'|'quit':
        print('게임 종료')
    case _:    
        print('잘못된 입력')
```

</details>

<details>
<summary>ex_match_case_02.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 제어문 - 조건문 응용
## - 다중 조건문을 간결하게 작정하는 문법
## - 3.10 버전부터 사용 가능
## - 형식 : match 데이터
##         ----case 패턴1:
##              ---- 실행코드
##              ---- 실행코드  
##         ----case 패턴2:
##              ---- 실행코드
##              ---- 실행코드 
##         ----case _:      <== else
##              ---- 실행코드
##              ---- 실행코드 
## ------------------------------------------------------------------
## 패턴 검사 -> 개수 길이 , 값 일치 여부
cmd = input("명령어 입력: ").split()

match cmd:                      # ['run']
    case ['start']:             print('게임 시작')
    case ['start', x]:          print(f'게임 시작 - {x}')        
    case [command]:             print(f'{command}')
    case [command, x]:          print(f'{command}명령어, 값 {x}')        
    case _:                     print('정의되지 않은 명령어') 



RED = 1
color = 99

match color:
    case 96:                            # 데이터 99 == color, 99==99
        print(f'{color}----')
    case RED:                           # RED = color
        print(f'{color}, {RED}')

print(f'RED => {RED}')
```

</details>

<details>
<summary>ex_while_01.py 원문 펼치기</summary>

```python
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
```

</details>

<details>
<summary>ex_while_02.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 제어문 - 반복문 (1) While
## - 반복의 조건식이 True일때 반복
## - 반복을 멈추는 조건/값 반드시 필요
## - 형식 : while 조건식:
##         ----실행코드
## ------------------------------------------------------------------
## 숫자 맞추기 게임
## -> 컴퓨터가 숫자 1개 결정
## -> 1~100
## -> 사용자로부터 숫자 입력 받아 높은지 낮은지 정답인지 등 출력
## -> UP/ DOWN/ BINGO
## 몇번만에 맞출지 반복횟수는 모르나 멈추는 조건 : 23 == 사용자 입력
KEY_NUM = 23
print("GAME START")   
while True:
    in_num = input("range 1~100(quit : X, x) : ").strip()
    # 반복 중단 조선 검사

    if in_num in ['X', 'x']:
        print("quit")
        break

    if in_num.isdecimal() and 1 <= int(in_num) <= 100:
        in_num = int(in_num)

        if in_num == KEY_NUM:
            print("BINGO")
            break                   # 반복 중단 조건
        
        elif in_num > KEY_NUM:
            print("DOWN")

        else :
            print("UP")
    else:
        print("range is only number 1~100")
print("GAME OVER")
```

</details>

<details>
<summary>ex_while_03.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 제어문 - 반복문 (1) While
## - 반복의 조건식이 True일때 반복
## - 반복을 멈추는 조건/값 반드시 필요
## - 형식 : while 조건식:
##         ----실행코드
## ------------------------------------------------------------------
## 3의 배수만 출력
## 1 ~ 30

num = 0

while num <= 30:
    num = num + 1
    if  num%3:
        print(f'{num} - 조건식으로 이동')
        continue        ## => 즉시 조건 검사식으로 이동 while num <= 30
    print(f'{num} - 3의 배수')
    num = num + 1
```

</details>

<!-- DAY_REVIEW_END -->
