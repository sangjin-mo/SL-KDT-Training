<!-- DAY_REVIEW_START -->

# 본 수업 DAY05 — 컴프리헨션·문자열 서식·함수

최종 보완: 2026-11-30. 현재 폴더의 수업 코드와 대화에서 복습한 내용을 기준으로 정리했습니다.

## 학습 목표

반복문을 컴프리헨션으로 바꾸고, 매개변수·인자·반환값을 구분해 재사용 가능한 함수를 만듭니다.

## 강의자료의 문법을 함수 연습에 적용하기

《PYTHON_제어문》의 중첩 순회·컴프리헨션을 먼저 확인하고, 《PYTHON_함수》의 함수 정의·호출·반환값·매개변수 순서로 읽습니다. [함수 연습 11문제](PYTHON_함수만들기연습_11문제_학생용.py)는 같은 기능을 한 번 정의한 뒤 여러 입력에서 재사용하는 연습입니다. 상세 풀이는 [과제·연습문제](#과제연습문제로-복습하기)에 있습니다.

| 문항 | 연습하는 문제 | 호출 후 확인할 것 |
| --- | --- | --- |
| 1~3 | 고정 인사 출력, 문자열 반환, 이름을 받아 인사 | 반환된 문자열을 변수에 저장해 다시 사용할 수 있는지 봅니다. |
| 4~7 | 합계, 두 배, 짝수 판정, 두 수 중 큰 값 | 계산 결과는 `return`하고 출력은 호출하는 쪽에서 합니다. 짝수 판정 결과는 `bool`입니다. |
| 8~9 | 기본 인사말과 가격 계산 | 인자를 생략한 호출과 직접 넣은 호출을 비교합니다. |
| 10 | 몇 개든 더하는 함수 | `*args`에 모인 값을 `sum()`에 전달합니다. |
| 11 | 메뉴형 사칙 연산 | 메뉴 입력, 숫자 입력, 함수 선택, 결과 출력의 순서를 확인합니다. |

### 문제 — 조건으로 원소를 걸러 낸 뒤 계산하기

문자열에서 짝수를 골라 세 배 한 목록을 만듭니다. 처리 순서는 **문자열 나누기 → 정수로 변환하기 → 짝수 확인 → 계산해서 모으기**입니다.

~~~python
nums = [int(part) for part in '1,2,3,4'.split(',')]
tripled_evens = [num * 3 for num in nums if num % 2 == 0]
print(tripled_evens)  # [6, 12]
~~~

결과 목록의 길이는 짝수의 개수입니다. 홀수를 그대로 유지하고 짝수만 변환하는 문제라면 `[num * 3 if num % 2 == 0 else num for num in nums]`을 쓰며 결과는 `[1, 6, 3, 12]`입니다.

### 문제 — 출력한 결과를 다음 계산에 사용하기

~~~python
def double(number):
    return number * 2

result = double(7)
print(result, result + 1)
~~~

~~~text
14 15
~~~

`return`은 호출한 곳에 14를 돌려줍니다. 함수 안에서 `print(number * 2)`만 호출하면 화면에는 14가 나오지만 `result`에 담기는 값은 `None`입니다. 메뉴형 계산기의 연산 함수도 값을 반환하도록 만들면 화면 서식과 계산을 각각 연습할 수 있습니다.

**다시 풀기.** 계산기에 0으로 나누는 입력이 들어왔을 때 어느 단계에서 처리할까요? 나눗셈 함수가 실제로 나누기 전에 분모가 0인지 확인할 수 있습니다. 메뉴 선택에서 사용 가능한 연산인지 검사하는 처리와는 다른 조건입니다. [DAY06의 딕셔너리 계산기](../DAY06/STUDY_NOTES.md)에서 연산자에 맞는 함수를 고르는 방법을 이어서 볼 수 있습니다.

## 개념과 코드 따라 하기

### 변환·필터링·조건부 표현식

필터 if는 for 뒤에서 원소를 제외합니다. if/else가 for 앞에 있으면 각 원소를 어떤 값으로 바꿀지 결정합니다.

```python
a = [1, 2, 3, 5, 8, 11]
tripled = [num * 3 for num in a]
only_even = [num * 3 for num in a if num % 2 == 0]
changed = [num if num % 2 else num * 3 for num in a]
print(f'{tripled}')
print(f'{only_even}')
print(f'{changed}')
```

**실행 결과**

```text
[3, 6, 9, 15, 24, 33]
[6, 24]
[1, 6, 3, 5, 24, 11]
```

### 문자열 숫자 변환과 2차원 평탄화

중첩 for는 일반 반복문과 동일하게 왼쪽 for부터 읽고, 마지막 식으로 결과를 만듭니다.

```python
data = '1,2,3,4,5'
nums = [int(value) for value in data.split(',')]
print(f'{nums}')
dim_two = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
dim_one = [num for row in dim_two for num in row]
print(f'{dim_one}')
```

**실행 결과**

```text
[1, 2, 3, 4, 5]
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

### 단어 길이와 키·값 뒤집기

키가 중복되면 나중 값이 덮어씁니다. 길이 4인 good과 kiwi를 뒤집을 때 good 정보가 사라집니다.

```python
word_list = ['good', 'christmas', 'kiwi', 'happy', 'new']
word_dict = {word: len(word) for word in word_list}
changed = {value: key for key, value in word_dict.items()}
print(f'{word_dict}')
print(f'{changed}')
unique_lengths = {len(word) for word in word_list}
print(f'{sorted(unique_lengths)}')
```

**실행 결과**

```text
{'good': 4, 'christmas': 9, 'kiwi': 4, 'happy': 5, 'new': 3}
{4: 'kiwi', 9: 'christmas', 5: 'happy', 3: 'new'}
[3, 4, 5, 9]
```

### 튜플 변환과 제너레이터 표현식

괄호로 둘러싼 (식 for ...)는 튜플 컴프리헨션이 아니라 제너레이터 표현식입니다. tuple()로 소비하면 튜플이 됩니다.

```python
values = (num * 2 for num in range(3))
print(f'{type(values).__name__}')
print(f'{tuple(values)}')
print(f'{tuple(values)}')
```

**실행 결과**

```text
generator
(0, 2, 4)
()
```

### 제목이 있는 구구단 리스트

각 단마다 제목 한 줄과 계산식 리스트를 연결하고, 바깥 컴프리헨션이 한 줄씩 모읍니다. 결과 저장과 화면 출력은 별개입니다.

```python
result = [line for d in range(2, 4)
          for line in [f'---{d}단---']
          + [f'{d} x {n} = {d * n}' for n in range(1, 4)]]
print('\n'.join(result))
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

### 출력 폭·소수·0 채우기

서식은 화면에 보이는 문자열을 조절합니다. 폭은 최소 너비이므로 값이 길면 잘리지 않습니다.

```python
print('오늘은 {month:02}월 {day:02}일 입니다.'.format(month=9, day=2))
number = 1
print(f'Image_Copy_{number:03}.jpg')
average = 89.345678
print(f'평균: {average:.1f}')
print(f'[{11:>5}] [{11:<5}] [{11:^5}]')
```

**실행 결과**

```text
오늘은 09월 02일 입니다.
Image_Copy_001.jpg
평균: 89.3
[   11] [11   ] [ 11  ]
```

### 함수 정의·호출·return

매개변수는 함수 정의의 이름이고, 인자는 호출할 때 전달하는 값입니다. return은 계산 결과를 호출 위치에 전달합니다.

```python
def add_num(num1, num2):
    result = num1 + num2
    return result

answer = add_num(7, 9)
print(f'합계: {answer}')
print(f'{add_num(num2=3, num1=5)}')

def get_width_height():
    return 1000, 1300

size = get_width_height()
w, h = get_width_height()
print(f'{size}')
print(f'가로: {w}, 세로: {h}')
```

**실행 결과**

```text
합계: 16
8
(1000, 1300)
가로: 1000, 세로: 1300
```

### print와 return은 다른 역할

print는 화면 출력입니다. return을 생략한 함수의 반환값은 None입니다.

```python
def hello():
    print('안녕하세요')

result = hello()
print(f'반환값: {result}')

def get_menu():
    return '김밥'

menu = get_menu()
print(f'오늘의 메뉴: {menu}')
```

**실행 결과**

```text
안녕하세요
반환값: None
오늘의 메뉴: 김밥
```

### 기본값과 가변 인자

기본값은 호출에서 생략한 인자에 사용합니다. *nums는 전달된 위치 인자를 튜플로 모읍니다.

```python
def greet(name, message='안녕하세요'):
    print(f'{name}님, {message}')

def total(cost, num=1):
    return cost * num

def add_all(*nums):
    return sum(nums)

greet('홍길동')
greet('홍길동', '반갑습니다')
print(f'{total(3000)}, {total(3000, 3)}')
print(f'{add_all(1, 2)}, {add_all(1, 2, 3, 4, 5)}, {add_all()}')
```

**실행 결과**

```text
홍길동님, 안녕하세요
홍길동님, 반갑습니다
3000, 9000
3, 15, 0
```

### 문자의 이진 표현 출력

문자별 코드 포인트를 구분해 출력합니다. UTF-8 바이트가 필요하면 encode를 사용해야 하며 아래 값과는 다를 수 있습니다.

```python
word = 'Go'
binary_text = ' '.join(bin(ord(char))[2:] for char in word)
print(f'{word} => {binary_text}')
```

**실행 결과**

```text
Go => 1000111 1101111
```

## 자주 쓰는 문법 정리

| 목적 | 문법 | 의미 |
|---|---|---|
| 리스트 생성 | `[식 for x in xs]` | 변환 결과 수집 |
| 필터 | `[식 for x in xs if 조건]` | 만족하는 원소만 |
| 선택 변환 | `[A if 조건 else B for x in xs]` | 모든 원소의 결과 선택 |
| dict 생성 | `{k: v for ...}` | 키·값 수집 |
| set 생성 | `{식 for ...}` | 중복 없는 결과 |
| 함수 정의 | `def f(x):` | 함수 생성 |
| 함수 호출 | `f(값)` | 실행하고 반환값 받기 |
| 기본값 | `def f(x=0):` | 생략 시 사용 |
| 가변 인자 | `def f(*xs):` | 위치 인자들을 tuple로 받기 |

## 실습할 때 주의할 점

`get_menu`는 함수 객체이고 `get_menu()`는 호출 결과입니다. `ex_func_01.py` 끝의 `w, h = get_width_height`는 함수 자체를 언패킹하려 하므로 TypeError이며 괄호가 필요합니다. `ex_func_02.py`의 `add_num(7, 0)`은 정상 호출입니다. 인자 불일치 오류라는 주석은 현재 코드에 맞지 않습니다.

`ex_comprehesion_3.py`의 일반 반복문은 if/else 안에서 append한 뒤 아래에서 또 append해 결과가 두 번씩 들어갑니다. 둘 중 한 방식만 사용합니다. `ex_comprehesion_6.py` 마지막 출력은 changeDict2를 출력해야 축약 방식의 결과를 확인할 수 있습니다. `ex_func_04.py`의 add_num은 인자 출력 실습으로, 합계를 반환하지는 않습니다.

함수 안의 지역 이름은 보통 함수 밖에서 직접 사용할 수 없습니다. 함수가 끝나도 반환되거나 다른 곳에서 참조되는 객체는 남을 수 있으므로 “모든 데이터가 즉시 사라진다”로 이해하지 않습니다. 짧은 컴프리헨션은 생성에, 복잡한 처리와 반복 출력은 일반 for문에 쓰는 편이 읽기 쉽습니다. 기본값으로 리스트 같은 가변 객체를 두는 것은 이후 별도로 주의해서 배웁니다.

계산기 복습에서는 수를 반복문 밖에서 0으로 초기화하고 매번 메뉴를 표시합니다. add/sub/mul/div는 계산값을 반환하고, 나눗셈은 호출 전에 두 번째 수가 0인지 검사합니다. 정상 정수 나눗셈 `/`도 float 결과이며, 출력 연산 기호를 각 메뉴에 맞춥니다. 함수 기본값은 반복문 밖의 num1·num2를 초기화하는 효과가 없습니다.

## 스스로 복습하기

- **질문:** 필터 if와 if/else의 위치 차이는?
  **확인:** 필터는 for 뒤, 결과 선택 if/else는 for 앞입니다.
- **질문:** return print(...)를 쓰면 무엇을 돌려주는가?
  **확인:** print의 반환값인 None입니다. 계산값 반환과 출력을 구분합니다.
- **질문:** 함수에 기본값이 있으면 인자를 반드시 모두 주는가?
  **확인:** 아닙니다. 기본값이 있는 매개변수는 생략할 수 있습니다.
- **질문:** 이 단원의 함수를 클래스로 묶으면 무엇이 달라지는가?
  **확인:** 계산기 숫자 같은 상태를 속성으로, 계산 동작을 메서드로 묶을 수 있습니다. 현재 문법 실습은 함수 형태로 복습합니다.

## 작성한 코드 찾아보기

- [ex_comprehesion_1.py](ex_comprehesion_1.py)
- [ex_comprehesion_2.py](ex_comprehesion_2.py)
- [ex_comprehesion_3.py](ex_comprehesion_3.py)
- [ex_comprehesion_4.py](ex_comprehesion_4.py)
- [ex_comprehesion_5.py](ex_comprehesion_5.py)
- [ex_comprehesion_6.py](ex_comprehesion_6.py)
- [ex_func_01.py](ex_func_01.py)
- [ex_func_02.py](ex_func_02.py)
- [ex_func_03.py](ex_func_03.py)
- [ex_func_04.py](ex_func_04.py)
- [ex_str_format.py](ex_str_format.py)
- [ex_test.py](ex_test.py)

## 수업 코드 원문

원문에는 학습 중 작성한 오류나 미완성 부분이 있을 수 있습니다. 위 해설의 수정 사항과 비교하며 읽습니다. 일반 수업 코드 원문입니다. 과제와 학생용 문제는 아래의 「과제·연습문제로 복습하기」에 별도로 정리했습니다.

<details>
<summary>ex_comprehesion_1.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 리스트 A 원소를 리스트 B에 넣어주세요
## 리스트 A 원소값에 3배를 곱해서 넣어주세요
## ------------------------------------------------------------------
## - sol(1)
a = [1, 2, 3, 5, 8, 11]
b = []

for num in a:
    b.append(num * 3)

print(f'a => {a}\nb => {b}')    

## - sol(2)
c = [ num * 3  for num in a]
#            --(1)--
#   --(2)--
print(f'a => {a}\nb => {b}\nc => {c}')
```

</details>

<details>
<summary>ex_comprehesion_2.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 리스트 A 원소를 리스트 B에 넣어주세요
## 리스트 A 원소값 짝수만 3배를 곱해서 넣어주세요
## ------------------------------------------------------------------
## - sol(1)
a = [1, 2, 3, 5, 8, 11]
b = []

for num in a:
    if not num%2:
        b.append(num * 3)

print(f'a => {a}\nb => {b}')    

## - sol(2)
c = [ num * 3  for num in a     if not num%2]
#            --(1)--
#                                   --(2)--
#    --(3)--    <---------------     True
print(f'a => {a}\nb => {b}\nc => {c}')
```

</details>

<details>
<summary>ex_comprehesion_3.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 리스트 A 원소를 리스트 B에 넣어주세요
## 리스트 A 원소값 짝수면 3배/ 홀수면 그대로 넣어주세요
## ------------------------------------------------------------------
## - sol(1)
a = [1, 2, 3, 5, 8, 11]
b = []

for num in a:
    if not num%2:
        b.append(num * 3)
    else:
        b.append(num)

    b.append(num if num%2 else num * 3)

print(f'a => {a}\nb => {b}')    

## - sol(2)
c = [ num  if num%2 else num * 3    for num in a]
#               --(1)--
#                                     --(2)--
#    --(3)--    <---------------       True
print(f'a => {a}\nb => {b}\nc => {c}')
```

</details>

<details>
<summary>ex_comprehesion_4.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 입력받은 str 타입 숫자를 저장한 리스트 -> int 형변환 다시저장
## ------------------------------------------------------------------
## - sol(1)

# data = '1,2,3,4,5,6,7,8,9'

# ## str -> int 형변환
# dataList = data.split(',')
# print(f'[str] {dataList}')
# for data in dataList:
#     data = int(data)
# print(f'[int] {dataList}')    

# ## => 원소 인덱스에 형변환 결과 저장
# ## => enumerate() : 원소 인덱스, 원소를 주는 반복자
# for idx, data in enumerate(dataList):
#     dataList[idx] = int(data)
# print(f'[int] {dataList}') 

## => List Comprehension
data = '1,2,3,4,5,6,7,8,9'
dataList = data.split(',')
dataList = [ int(data)for data in dataList]
print(f'[int] {dataList}')
```

</details>

<details>
<summary>ex_comprehesion_5.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## [[1,2,3],[4,5,6],[7,8,9]] 2d -> 1d [1,2,3,4,5,6,7,8,9]
## ------------------------------------------------------------------

## ------------------------------------------------------------------
dimTwo = [[1,2,3],[4,5,6],[7,8,9]]

## 2d -> 1d
dimOne = []

for row in dimTwo:      ## List
#    print(row)
    for num in row:     ## 원소
#        print(num)
        dimOne.append(num)
print(f'2D -> 1D: {dimOne}')    
## ------------------------------------------------------------------
dimOne2 = [ num for row in dimTwo    for num in row ]  
#                     --(1)--
#                                        --(2)-- 
#             --(3)--                                  
print(f'2D -> 1D: {dimOne2}')  


## -----------------------------------------------------------------
## 2 ~ 9단 Listcomperhension
dan = [2,3,4,5,6,7,8,9]
num = [1,2,3,4,5,6,7,8,9]
result = [line for d in dan for line in [f'---{d}단---'] + [f'{d} x {n} = {d * n}' for n in num]]

for gugu in result:
    print(f'{gugu}')
```

</details>

<details>
<summary>ex_comprehesion_6.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 단어 5개 저장하는 리스트가 있는데 각 단어별 몇개의 원소를 가지는지 저장
## ------------------------------------------------------------------
wordList = ['good', 'christmas', 'kiwi', 'happy', 'new']
wordDict = {}
## for
for w in wordList:
    # key - word, value - number
    wordDict[w] = len(w)
print(wordList, wordDict, sep = '\n')
## ------------------------------------------------------------------
## 축약방식
wordDict2 = { w : len(w)  for w in wordList }
print(wordList, wordDict2, sep = '\n')
## ------------------------------------------------------------------
## 현재 dict의 key <=> value 상호 변경한 dict 만들기
## ------------------------------------------------------------------
## 변환전 : {'good': 4, 'christmas': 9, 'kiwi': 4, 'happy': 5, 'new': 3}
## 변환후 : {4: 'kiwi', 9: 'christmas', 5: 'happy', 3: 'new'}
## ------------------------------------------------------------------
## 일반 방식
## ------------------------------------------------------------------
print(f'변환전 : { wordDict}')

changeDict = {}

for k,v in wordDict.items():
    changeDict[v] = k
print(f'변환후 : { changeDict}')
## ------------------------------------------------------------------
## 축약방식
## ------------------------------------------------------------------
changeDict2 = { v:k for k ,v in wordDict.items() }
print(f'변환후 : { changeDict}')
```

</details>

<details>
<summary>ex_func_01.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
##                  사용자 정의 함수
## ------------------------------------------------------------------
## 함수 이름: hello
## 함수 기능: 인사 메시지 출력 기능
## 매개 변수: - 파라미터 : 함수 코드에서 사용할 데이터들
## 반환 결과: - return  : 함수 코드 수행 결과값
##                       호출한 곳으로 전달되는 값
## ------------------------------------------------------------------
def hello():
    print("hello!")
## ------------------------------------------------------------------
## 함수 사용 => 함수 호출: 함수명()
## ------------------------------------------------------------------
hello()
hello()
## ------------------------------------------------------------------
## 함수 이름: get_locale_name
## 함수 기능: 지역명 반환 함수
## 매개 변수: - 파라미터 : 함수 코드에서 사용할 데이터들
## 반환 결과: - return  : 지역명
## ------------------------------------------------------------------
def get_locale_name():
    return '대구'

## ------------------------------------------------------------------
## 함수 사용 => 함수 호출: 함수명()
## ------------------------------------------------------------------
print("지역명: ", get_locale_name())    ## 반환결과 사용하지 않아서 저장 x

locale = get_locale_name()             ## 반환결과 계속 사용하는 경우 저장
## ------------------------------------------------------------------
## 함수 이름: get_width_height
## 함수 기능: 가로 세로 크기 반환
## 매개 변수: - 파라미터 : 함수 코드에서 사용할 데이터들
## 반환 결과: - return  : 가로 세로
## ------------------------------------------------------------------
def get_width_height():
    return 1000, 1300

size = get_width_height     ## 팩킹
w, h = get_width_height     ## 언팩킹
w, _ = get_width_height     ## 필요없는 값은 _처리
```

</details>

<details>
<summary>ex_func_02.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
##                  사용자 정의 함수
##
## - 매개변수/파라미터 : 함수가 전달받은 데이터를 저장하는 변수
##                  : 함수만 사용 가능함/ 함수가 종료되면 사라짐
## - 인자/ argument : 함수에 전달되는 데이터
## ------------------------------------------------------------------
## 함수 이름: add_num
## 함수 기능: 2개의 숫자 덧셈 후 결과 반환
## 매개 변수: - 파라미터 : num1, num2
## 반환 결과: - return  : result
## ------------------------------------------------------------------
def add_num(num1, num2):
    result = num1 + num2
    return result
## ------------------------------------------------------------------
## 함수 사용 => 함수 호출: 함수명()
## ------------------------------------------------------------------
add_num(6,8)
print(add_num(7,9))
print(add_num(7,0))   ## 매개변수 인자 불일치 ERROR
## ------------------------------------------------------------------
## 함수 이름: save_person
## 함수 기능: 개인정보 저장 함수
## 매개 변수: - 파라미터 : name, job, gender
## 반환 결과: - return  : 저장완료 메시지
## ------------------------------------------------------------------
def save_person(name, job, gender):
    person = [name, job, gender]
    print(f'person => {person}')
    return "저장완료"

## 매개변수와 인자 순서 일치   이름 직업 성별
save_person("홍길동","의적","여")
save_person(gender="여",name="홍길동",job="의적")

## ------------------------------------------------------------------
## 함수 사용 => 함수 호출: 함수명()
## ------------------------------------------------------------------

## ------------------------------------------------------------------
## 함수 이름: get_width_height
## 함수 기능: 가로 세로 크기 반환
## 매개 변수: - 파라미터 : 함수 코드에서 사용할 데이터들
## 반환 결과: - return  : 가로 세로
## ------------------------------------------------------------------
def get_width_height():
    return 1000, 1300

size = get_width_height()     ## 팩킹
w, h = get_width_height()     ## 언팩킹
w, _ = get_width_height()    ## 필요없는 값은 _처리
```

</details>

<details>
<summary>ex_func_03.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
##                  사용자 정의 함수
##
## - 매개변수 개수와 인자 개수 : 일치[필수]
## - 매개변수 = 기본값 : Default 매개변수
## ------------------------------------------------------------------
## 함수 이름: add_num
## 함수 기능: 2개의 숫자 덧셈 후 결과 반환
## 매개 변수: - 파라미터 : num1 = 0, num2 = 0 인자 전달 받지 못할때 사용 기본값, 디폴트값 
## 반환 결과: - return  : result
## ------------------------------------------------------------------
def add_num(num1 = 0, num2 = 0):
    print(f'num1 = {num1}, num2 = {num2}', end ='    ')
    result = num1 + num2
    return result
## ------------------------------------------------------------------
## 함수 사용 => 함수 호출: 함수명()
## ------------------------------------------------------------------

print("인자 x =>", add_num())
print("인자 1 =>", add_num(10))
print("인자 1 =>", add_num(num2 = 100))
print("인자 2 =>", add_num(num2 = 100, num1 = 10))
print("인자 2 =>", add_num(100, 100))
```

</details>

<details>
<summary>ex_func_04.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
##                  사용자 정의 함수
##
## - 매개변수 개수와 인자 개수 : 일치[필수]
## - 가변인자 : 인자 0 ~ n 개 ==> *매개변수
## ------------------------------------------------------------------
## 함수 이름: add_num
## 함수 기능: n개의 숫자 덧셈 후 결과 반환
## 매개 변수: - 파라미터 : *nums        <- 0개 ~ n개 값 저장 가능한 매개변수
## 반환 결과: - return  : result
## ------------------------------------------------------------------
def add_num(*nums):
    print(nums)
## ------------------------------------------------------------------
## 함수 사용 => 함수 호출: 함수명()
## ------------------------------------------------------------------
add_num()
add_num(1)
add_num(1,2,5,8,9,11,32,56,8,2)
add_num(6,7,8)

print()
print(11)
print(1,2,3,4,5, sep = "^^")
## ------------------------------------------------------------------
## 함수 사용 => 함수 호출: 함수명()
## ------------------------------------------------------------------
# print("인자 x =>", add_num())
# print("인자 1 =>", add_num(10))
# print("인자 1 =>", add_num(num2 = 100))
# print("인자 2 =>", add_num(num2 = 100, num1 = 10))
# print("인자 2 =>", add_num(100, 100))
def add_val(n2, n1 = 5):
    print(f'n1 => {n1}, n2 => {n2}')
```

</details>

<details>
<summary>ex_str_format.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 문자열 출력 형식 설정
## - 형식지정자: %d %f %s %x => ' %d '%변수명
## - f-string : f'  {변수명} {데이터} '
## - str.format() 메서드 : 문자열 안에 {}가 있는 부분에 채워짐
## ------------------------------------------------------------------
## format() 메서드
## ------------------------------------------------------------------
msg1 = '오늘은 {}월 {}일 입니다.'.format(11, 27)
msg2 = '오늘은 {m:02}월 {d1:02}일 입니다. {d2:1}일은 크리스마스'.format(d1 = 2, m = 9, d2 = 25)
filename = 'Image_Copy_{:03}.jpg, Image_Copy_{:03}.jpg, Image_Copy_{:03}.jpg'.format(1, 123, 1234)
value = "평균 {:10.6f}".format(9.1234567891234567)
print(msg1, msg2, filename,value, sep = '\n')
## ------------------------------------------------------------------
## f-string
## ------------------------------------------------------------------
year , month, day = 2026, 12, 25
avg = 89.345678
msg  = f'오늘은 날씨가 따뜻합니다. {year}/{month:0<4}/{day:0^4} 크리스마스.'
msg2 = f'우리반 평균: {avg:.3f}'
print(msg, msg2)
```

</details>

<details>
<summary>ex_test.py 원문 펼치기</summary>

```python
## ------------------------------------------------------------------
## 사용자로부터 입력받은 단어를 기계어로 변환 - 출력
## ------------------------------------------------------------------
word = input("word: ").strip()

if len(word) > 0 and word.isalpha():
    conv_str = ''
    for char in word:
        conv_str += bin(ord(char))[2:] # remove 0b
    print(f'{word} => {conv_str}')    

else:
    print(f'{word} is not word')

## ------------------------------------------------------------------
## tree
## ------------------------------------------------------------------
```

</details>

<!-- DAY_REVIEW_END -->

---

<!-- EXERCISE_REVIEW_START -->

## 과제·연습문제로 복습하기

2026-11-30 보완: 다시 올린 과제와 학생용 연습 파일을 이번 정리에 포함했습니다. 문제 원본과 작성 코드는 유지하고, 이 절에 해설과 예시를 덧붙입니다.

### PYTHON_함수만들기연습_11문제_학생용.py

[실제 작성한 Python 파일 열기](PYTHON_함수만들기연습_11문제_학생용.py) · 11문제

| 구분 | 번호 | 문제 |
|---|---|---|
| 함수 | 1 | 인사하는 함수 |
| 함수 | 2 | 값을 돌려주는 함수 |
| 함수 | 3 | 이름을 받아 인사하기 |
| 함수 | 4 | 두 수를 더하는 함수 |
| 함수 | 5 | 두 배로 만드는 함수 |
| 함수 | 6 | 짝수인지 알려 주는 함수 |
| 함수 | 7 | 더 큰 수를 돌려주는 함수 |
| 함수 | 8 | 기본값이 있는 인사 |
| 함수 | 9 | 기본값이 있는 가격 계산 |
| 함수 | 10 | 몇 개든 더하는 함수 |
| 함수 | 11 | 메뉴가 있는 사칙 연산 계산기 |

문제별 제목을 눌러 풀이 흐름과 소스코드, 실행 예시를 펼쳐 보세요. 입력 안내 문구는 생략하고 출력값만 표시했습니다.

<details>
<summary>(1) 인사하는 함수</summary>

**풀이 흐름**

hello 안에서는 인사 한 번만 출력하고, 함수 밖에서 두 번 호출합니다.

**현재 작성 코드**

```python
def hello():
    print("안녕하세요")
    
hello()
hello()
```

**실행 결과**

```text
안녕하세요
안녕하세요
```

</details>

<details>
<summary>(2) 값을 돌려주는 함수</summary>

**풀이 흐름**

get_menu는 문자열을 return하고, 호출 결과를 menu에 저장한 뒤 출력합니다.

**현재 작성 코드**

```python
def get_menu():
    return '김밥'
menu = get_menu()
print(f'오늘의 메뉴: {menu}')
```

**실행 결과**

```text
오늘의 메뉴: 김밥
```

</details>

<details>
<summary>(3) 이름을 받아 인사하기</summary>

**풀이 흐름**

이름 입력은 함수 밖에서 하고, 입력값을 인자로 전달합니다.

**입력 예시**

```text
홍길동
```

**현재 작성 코드**

```python
def greet(name):
    print(f'{name}님, 안녕하세요')
name = input('name: ')
greet(name)
```

**실행 결과**

```text
홍길동님, 안녕하세요
```

</details>

<details>
<summary>(4) 두 수를 더하는 함수</summary>

**풀이 흐름**

두 번 입력받아 각각 int로 변환하고, add의 반환값을 출력합니다.

**입력 예시**

```text
3
5
```

**현재 작성 코드**

```python
def add(num1 = 0, num2 = 0):
    return num1 + num2
num1 = int(input('첫 번째 수: '))
num2 = int(input('두 번째 수: '))
print(f'{add(num1, num2)}')
```

**실행 결과**

```text
8
```

</details>

<details>
<summary>(5) 두 배로 만드는 함수</summary>

**풀이 흐름**

double(num)의 반환값을 다시 double의 인자로 전달하면 네 배가 됩니다.

**입력 예시**

```text
7
```

**현재 작성 코드**

```python
def double(num):
    return num * 2
num = int(input('정수: '))
print(double(num))
print(double(double(num)))
```

**실행 결과**

```text
14
28
```

</details>

<details>
<summary>(6) 짝수인지 알려 주는 함수</summary>

**풀이 흐름**

나머지가 0인지 비교한 bool을 그대로 반환합니다.

**입력 예시**

```text
8
```

**현재 작성 코드**

```python
def is_even(num):
    return num%2==0
num = int(input('정수: '))
print(is_even(num))
```

**실행 결과**

```text
True
```

</details>

<details>
<summary>(7) 더 큰 수를 돌려주는 함수</summary>

**풀이 흐름**

두 값을 비교해 큰 값을 반환합니다. 수업에서 허용한 조건부 표현식으로 작성했습니다.

**입력 예시**

```text
12
30
```

**현재 작성 코드**

```python
def bigger(num1, num2):
    return num1 if num1>num2 else num2
num1 = int(input('첫 번째 수: '))
num2 = int(input('두 번째 수: '))
print(f'큰 수: {bigger(num1, num2)}')
```

**실행 결과**

```text
큰 수: 30
```

</details>

<details>
<summary>(8) 기본값이 있는 인사</summary>

**풀이 흐름**

인사말 인자를 생략하면 기본값, 전달하면 그 인사말을 사용합니다.

**입력 예시**

```text
홍길동
```

**현재 작성 코드**

```python
def greet(name,message = '안녕하세요'):
    print(f'{name}님, {message}')
name = input('name: ')
greet(name)
greet(name, '반갑습니다')
```

**실행 결과**

```text
홍길동님, 안녕하세요
홍길동님, 반갑습니다
```

</details>

<details>
<summary>(9) 기본값이 있는 가격 계산</summary>

**풀이 흐름**

가격만 입력받습니다. 개수는 생략하거나 3을 전달해 기본값 동작을 비교합니다.

**입력 예시**

```text
3000
```

**현재 작성 코드**

```python
def total(cost, num = 1):
    return cost*num
cost = int(input('cost: '))
print(total(cost))
print(total(cost, 3))
```

**실행 결과**

```text
3000
9000
```

</details>

<details>
<summary>(10) 몇 개든 더하는 함수</summary>

**풀이 흐름**

*num에 위치 인자가 튜플로 모입니다. sum(())은 0입니다.

**현재 작성 코드**

```python
def add_all(*num):
    return sum(num)

print(add_all(1, 2))
print(add_all(1, 2, 3, 4, 5))
print(add_all())
```

**실행 결과**

```text
3
15
0
```

</details>

<details>
<summary>(11) 메뉴가 있는 사칙 연산 계산기</summary>

**풀이 흐름**

수 초기화 → 메뉴 반복 → 입력/계산 분기 → 0 나눗셈 검사 → 6에서 break 순서입니다.

**입력 예시**

```text
1
12
4
2
5
6
```

**현재 작성 코드**

```python
def add(num1 = 0, num2 = 0):
    return num1 + num2
def sub(num1 = 0, num2 = 0):
    return num1 - num2
def mul(num1 = 0, num2 = 0):
    return num1 * num2
def div(num1 = 0, num2 = 0):
    return num1 / num2 

num1 = 0
num2 = 0

while 1:
    print('1. 입력\n2. 덧셈\n3. 뺄셈\n4. 곱셈\n5. 나눗셈\n6. 종료')
    menu = int(input('menu: '))

    if menu == 6:
        print('종료합니다')
        break

    elif menu == 1:    
        num1 = int(input('첫 번째 수: '))
        num2 = int(input('두 번째 수: '))

    elif menu == 2:    
        print(f'{num1} + {num2} = {add(num1, num2)}')
    
    elif menu == 3:    
        print(f'{num1} - {num2} = {sub(num1, num2)}')
    
    elif menu == 4:    
        print(f'{num1} x {num2} = {mul(num1, num2)}')
    
    elif menu == 5:    
        print(f'{num1} / {num2} = {div(num1, num2)}') if num2 else print('0 으로 나눌 수 없습니다')

    else:
        print('1 ~ 6 중에서 고르세요')
```

**실행 결과**

```text
1. 입력
2. 덧셈
3. 뺄셈
4. 곱셈
5. 나눗셈
6. 종료
1. 입력
2. 덧셈
3. 뺄셈
4. 곱셈
5. 나눗셈
6. 종료
12 + 4 = 16
1. 입력
2. 덧셈
3. 뺄셈
4. 곱셈
5. 나눗셈
6. 종료
12 / 4 = 3.0
1. 입력
2. 덧셈
3. 뺄셈
4. 곱셈
5. 나눗셈
6. 종료
종료합니다
```

</details>

#### 계산기 추가 복습

입력 전 계산, 네 가지 연산, 0으로 나누기, 범위 밖 메뉴, 종료를 확인했습니다. `div(7, 0)` 자체는 ZeroDivisionError이지만 현재 메뉴 코드가 호출 전에 0을 검사하므로 사용자 흐름에서는 오류를 막습니다. 숫자가 아닌 메뉴 입력은 현재 범위 밖이므로 int 변환 오류가 날 수 있습니다.

```text
초기값 num1=0, num2=0
  → 메뉴 표시 및 선택
  → 1: 두 수 입력 후 메뉴로
  → 2~4: 함수 계산 및 결과 출력 후 메뉴로
  → 5: 0 검사 → 계산 또는 안내 → 메뉴로
  → 6: 종료
  → 그 외: 안내 후 메뉴로
```

<!-- EXERCISE_REVIEW_END -->
