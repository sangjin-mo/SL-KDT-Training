<!-- DAY_REVIEW_START -->

# 준비교육 DAY04 — 문자열 처리 종합

최종 보완: 2026-11-30. 현재 폴더의 수업 코드와 대화에서 복습한 내용을 기준으로 정리했습니다.

## 학습 목표

슬라이싱과 문자열 메서드로 검색·치환·분리·결합하고, 문자와 코드값의 관계를 이해합니다.

## 개념과 코드 따라 하기

### 간격·역순·문자열 길이

공백도 길이와 인덱스에 포함됩니다.

```python
msg = 'Merry Christmas! Happy New Year 2027! '
print(f'길이: {len(msg)}')
print(f'{msg[6:15]}')
print(f'{msg[32:37]}')
print(f'끝 문자: {msg[-1]!r}')
print(f'{"abcdef"[::2]} / {"abcdef"[::-1]}')
```

**실행 결과**

```text
길이: 38
Christmas
2027!
끝 문자: ' '
ace / fedcba
```

### 검색과 치환

find는 못 찾으면 -1, index는 못 찾으면 ValueError입니다. replace는 새 문자열을 반환합니다.

```python
sentence = '나는 사과와 사과 주스를 좋아해'
print(f'{sentence.count("사과")} 번')
print(f'위치: {sentence.find("사과")}')
print(f'{sentence.replace("사과", "포도")}')
print(f'{sentence.find("바나나")}')
```

**실행 결과**

```text
2 번
위치: 3
나는 포도와 포도 주스를 좋아해
-1
```

### 나누고 이어 붙이기

split은 리스트를 반환하고, 구분자.join은 문자열 조각을 연결합니다.

```python
date = '1999-01-09'
parts = date.split('-')
print(f'{parts}')
print(f'{"/".join(parts)}')
print(f'{"  Hello Python  ".strip().upper()}')
```

**실행 결과**

```text
['1999', '01', '09']
1999/01/09
HELLO PYTHON
```

### 문자 코드와 이진 표현

ord는 유니코드 코드 포인트, bin은 정수의 이진수 문자열입니다. 이것은 CPU 명령어인 기계어로 번역하는 작업과 다릅니다.

```python
char = 'G'
print(f'{ord(char)}')
print(f'{chr(71)}')
print(f'{bin(ord(char))}')
print(f'{bin(ord(char))[2:]}')
```

**실행 결과**

```text
71
G
0b1000111
1000111
```

## 자주 쓰는 문법 정리

| 기능 | 메서드·함수 | 결과 |
|---|---|---|
| 대소문자 | `upper`, `lower`, `swapcase` | 새 str |
| 검색 | `find`, `index` | 첫 위치 |
| 횟수 | `count` | 겹치지 않는 등장 횟수 |
| 치환 | `replace(old, new)` | 새 str |
| 분리·결합 | `split`, `join` | list / str |
| 공백 제거 | `strip`, `lstrip`, `rstrip` | 양쪽 / 왼쪽 / 오른쪽 |
| 문자 검사 | `isalpha`, `isdecimal`, `isalnum` | bool |

## 실습할 때 주의할 점

`isalpha()`는 한글 등 영문 이외의 문자도 참일 수 있습니다. 영문·숫자만 허용할 때는 `text.isascii() and text.isalnum()`을 사용합니다. `rstrip(".txt")`는 확장자 전체가 아니라 지정 문자들을 오른쪽에서 제거합니다. 정확한 접미사 제거는 `removesuffix(".txt")`입니다. 문자열은 불변이므로 메서드 결과를 저장해야 이후에도 사용할 수 있습니다.

## 스스로 복습하기

- **질문:** "01"을 int로 변환했다가 출력하면?
  **확인:** 1이 됩니다. 날짜의 앞자리 0을 유지하려면 문자열로 둡니다.
- **질문:** word.upper()를 쓰려는데 word가 리스트라면?
  **확인:** 문자열 메서드를 사용할 수 없습니다. 문장 입력에 불필요한 split을 붙이지 않습니다.

## 작성한 코드 찾아보기

- [ex_str_01.py](ex_str_01.py)
- [ex_str_02.py](ex_str_02.py)
- [ex_str_03.py](ex_str_03.py)
- [ex_str_04.py](ex_str_04.py)
- [ex_str_05.py](ex_str_05.py)
- [ex_str_06.py](ex_str_06.py)

## 수업 코드 원문

원문에는 학습 중 작성한 오류나 미완성 부분이 있을 수 있습니다. 위 해설의 수정 사항과 비교하며 읽습니다. HW 파일은 포함하지 않습니다.

<details>
<summary>ex_str_01.py 원문 펼치기</summary>

```python
# -----------------------------------------------------------------------
# 파이썬 데이터 종류 - 문자열 str 타입
# - 문자 1개, 문자 여러개 동일 타입 취급
# - ' ', " ", """ """ 안에 데이터 넣기
# - 클래스 정의 => 데이터는 메모리 힙에 저장 => 객체 생성 사용
# -----------------------------------------------------------------------
msg = "Merry Christmas! Happy New Year 2027! "
#                 1         2         3    
#      01234567890123456789012345678901234567
#              3         2         1        -
#      87654321098765432109876543210987654321
# 
print(msg)
print(msg[6:15]) # 6~15: 크리스마스

# => 2027!
print(msg[32:37], msg[32:37]) # 끝 생략 가능
# => Merry
print(msg[0:5], msg[ :5])     # 처음 생략 가능

# => 전부다
print(msg[0:37], msg[ : ])

# ------------------------------------------------------------------------
# 홀수 인덱스만 출력 MryCrsms ap e er22!
# 연속적인 문자 선택 또는 규칙적인 문자 선택 가능
# 변수명[시작인덱스 : 끝인덱스 : 간격]
# 간격 -> 증가방향 2: 2칸씩 띄어쓰기 -1: 거꾸로 읽기
# ------------------------------------------------------------------------
print(msg, msg[ : :2], sep = '\n')
print(msg[ : :-1])

# data = "abc1abc2abc3abc4abc5" 숫자만 출력
#         0         1
#         01234567890123456789
data = "abc1abc2abc3abc4abc5"
print(data[3: :4])
print(data[ : :-1])
```

</details>

<details>
<summary>ex_str_02.py 원문 펼치기</summary>

```python
# -----------------------------------------------------------------------
# 파이썬 데이터 종류 - 문자열 str 타입
# - 관련 내장함수 : len() - 원소 개수 반환
# 원소의 개수 반환 => len
msg = "Merry Christmas! Happy New Year 2027!"
print(f"{msg}의 원소 개수 => {len(msg)}개")

# 기본 데이터 타입 정수 실수 논리 값은 원소 없음
print(f"'123'의 원소 개수 => {len('123')}개")
```

</details>

<details>
<summary>ex_str_03.py 원문 펼치기</summary>

```python
# -----------------------------------------------------------------------
# 파이썬 데이터 종류 - 문자열 str 타입
# - 연산자 : + => 문자열 연결  
#           * => 문자열 반복
#     비교연산 => True/False
# 원소의 개수 반환 => len
msg1 = "good"
msg2 = "luck"

# => 덧셈 : str + str
print(f"{msg1} + {msg2} => {msg1 + msg2}")
print(f"{msg1} + {2027} => {msg1 + str(2027)}")
print(f"{msg1} + {'msg2'} => {msg1 + 'msg2'}")

# => 곱셈 : str * 정수 => 문자열 반복 연결
print(f"{msg1} * 3 => {msg1 * 3}")

# => 비교 : > < >= <= == != 
# => 결과 : True/False
# 같은 인덱스의 원소끼리 비교
print(f'"a" > "b"   => {"a" > "b"}')
print(f'"ac" > "ab" => {"ac" > "ab"}')

# => 멤버 연산자 : 원소 in 데이터, 원소 not in 데이터
# => 결과 : True/False
msg = "Luck"

print(f' l in {msg} => {"l" in msg}')
print(f' L in {msg} => {"L" in msg}')
print(f' uc in {msg} => {"uc" in msg}')
print('-' * 30)
print(f' l not in {msg} => {"l" not in msg}')
print(f' L not in {msg} => {"L" not in msg}')
print(f' uc not in {msg} => {"uc" not in msg}')

print(f' 1 in {"123"} => {"1" in "123"}')
```

</details>

<details>
<summary>ex_str_04.py 원문 펼치기</summary>

```python
# -----------------------------------------------------------------------
# 파이썬 제공 내장함수
# -----------------------------------------------------------------------
# 1) 원소 개수 반환 함수 : len() => 
data = "오늘은 좋은날"

print(f"{data} 원소 개수: {len(data)}개")

# ----------------------------------------------------------------------
# 2) 최소 최대 반환  함수 : min() max()
# => index 문자 단위 코드 비교 - 아스키 코드 값
data = "Good"

print(f"{data} 최소값: {min(data)}")
print(f"{data} 최대값: {max(data)}")

# ----------------------------------------------------------------------
# 3) 코드값 변환 / 문자로 변환 함수 : ord(문자1개) / chr(코드정수)
# cp949 , Utf-8
# bin(정수) => 2진수 문자열 
print(f'{data[0]}의 코드값 : {ord( data[0] )} - { bin( ord(data[0]) ) }')
print(f'{data[1]}의 코드값 : {ord( data[1] )} - { bin( ord(data[1]) ) }')
print(f'{data[-1]}의 코드값 : {ord( data[-1] )} - { bin( ord(data[-1]) ) }')

print(f'코드값 {71}의 문자 : {chr( 71 )}')
print(f'코드값 {100}의 문자 : {chr( 100 )}')
print(f'코드값 {111}의 문자 : {chr( 111 )}')
```

</details>

<details>
<summary>ex_str_05.py 원문 펼치기</summary>

```python
# -----------------------------------------------------------------------
# 파이썬 문자열 전용 메서드 사용법 : 변수명.메서드명()
# class str : str을 나타내는 변수들 => 속성, 필드, 어트리뷰트 
# 사용하는 함수들 => 메서드
# 파이썬 : 힙 영역에 저장 후 주소를 변수에 저장 
# age = 10 => age.번수명() age.메서드명 ()
# C, java : 기본 타입을 스택 영역에 저장하고 변수를 지정
# 문자열 저장 문법 : 변수명 = '데이터' = str('데이터)
# -----------------------------------------------------------------------
# => str 타입 인스턴스 생명
msg = "Good Luck" # Good luck 저장 주소
# => str 전용 메서드 사용
# => (1) 대소문자 변환 메서드
msg = msg.upper() # GOOD LUCK 저장 주소
msg = msg.lower() # good luck 저장 주소
msg = msg.swapcase() # 대문자 소문자 변환 

# => (2) 원소의 인덱스 반환 메서드
# fine() 메서드 : 0을 포함한 양수 인덱스, 없으면 -1 반환
# index() 메서드 : 0을 포함한 양수 인덱스, 없으면 Error 반환
# 가장 먼저 발견된 문자/문자열 인덱스 반환
data = "HappyHappy"
print(f'H index => {data.find("H")} , {data.index("H")}')
# print(f'h index => {data.find("h")} , {data.index("h")}')
print(f'ap index => {data.find("ap")} , {data.index("ap")}')

# find(문자열, 시작인덱스, 끝인덱스)  : 지정된 범위안에서 원소 인덱스 찾기
# index(문자열, 시작인덱스, 끝인덱스) : 지정된 범위안에서 원소 인덱스 찾기
print(f'H index => {data.find("H", 1)} , {data.index("H", 1)}')
print(f'H index => {data.find("H", 1, 6)} , {data.index("H", 1, 6)}')

# -----------------------------------------------------------------------
# => (3) 원소 값 변경 메서드 => replace()
# - 동일한 문자열 전체 또는 일부 변경
# - 지정 범위 내 문자열 전체 또는 일부 변경
# -----------------------------------------------------------------------
data = "Good Good"

# 'G' => 'g'
# data[0] = 'g' 미지원 기능, Error 발생

data1 = data.replace('G', 'g')
print(f'{data} => {data1}')

data1 = data.replace('G', 'g', 1)
print(f'{data} => {data1}')

# -----------------------------------------------------------------------
# => (4) 문자열 데이터의 타입을 검사하는 메서드 => isXXXX() : True/False
# -----------------------------------------------------------------------
data = "261123"

# isdecimal() < isdigit() < isnumeric()
print(f"{data} => {data.isdigit()}")
print(f"{data} => {data.isalnum()}")
print(f"{data} => {data.isdecimal()}")
print(f"{data} => {data.isnumeric()}")

data = "오늘은좋은날"
print(f"{data} => {data.isalpha()}")
```

</details>

<details>
<summary>ex_str_06.py 원문 펼치기</summary>

```python
# -----------------------------------------------------------------------
msg = "Good Luck"
# -----------------------------------------------------------------------
# (5) 문자열 분리하는 메서드 : split()
# 분류 기준 [기] 공백
# 1개의 문자열 => 여러 개의 문자열 반환 (리스트로 반환)
# -----------------------------------------------------------------------
# [기본값 - 공백]
result = msg.split()
print(f"{msg} 분리 => {result}")

# [설정값 - ':']
result = msg.split(':')
print(f"{msg} 분리 => {result}")

# [설정값 - 'L']
result = msg.split('L')
print(f"{msg} 분리 => {result}")

# -----------------------------------------------------------------------
# (6) 문자열 연결하는 메서드 : joim()
# 연결 문자열을 문자열 사이에 추가해서 연결
# 연결_문자열.join(문자열 여러개)
# -----------------------------------------------------------------------
msg = "Good Luck Happy Day"

# 1개의 문자열 => 4개의 문자열
result = msg.split()

print('*'.join(result) , ''.join(result))

# -----------------------------------------------------------------------
# (7) 문자열 앞부분/끝부분 공백/특정문자 제거 메서드 : strim() 
# - strip()  : 앞부분/끝부분의 공백/특정문자 제거
# - rstrip() : 앞부분의 공백/특정문자 제거
# - lstrip() : 끝부분의 공백/특정문자 제거
# -----------------------------------------------------------------------
msg = "  Good Luck   "

print(f"{msg} 양쪽 공백 제거 => [전] {len(msg)} 개 - [후] {len(msg.strip())} 개")
print(f"{msg} 오른쪽/끝부분 공백 제거 => [전] {len(msg)} 개 - [후] {len(msg.rstrip())} 개")
print(f"{msg} 왼 쪽/앞부분 공백 제거 => [전] {len(msg)} 개 - [후] {len(msg.lstrip())} 개")

datafile = "info.txt"
print(f"오른쪽 끝부분 특정 문자열 제거 => [전] {datafile} - [후] {datafile.rstrip('.txt')}")
```

</details>

<!-- DAY_REVIEW_END -->
