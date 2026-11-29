> 이 폴더는 준비교육 DAY02입니다. 입력·출력·파일 저장은 후반의 「준비교육 DAY02」에서 복습합니다. 기존 객체·리스트·튜플 자료도 유지했습니다. [본 수업 DAY02 자료](../%7B01%7D_PYTHON/DAY02/STUDY_NOTES.md)와 구분해서 읽으세요.

# DAY02 — 객체·리스트·튜플 공부자료

[자료형별 메서드·내장함수 사용법과 결과 정리표](DATATYPE_REFERENCE.md)

정리일: 2026-11-25. `{01}_PYTHON/DAY02`에 저장된 실습 코드를 바탕으로 작성했다. 파일 작성 시각만으로 수업 날짜를 단정하지 않으며, HW 풀이는 포함하지 않는다.

## 1. 객체, 속성, 메서드

객체는 데이터와 관련 기능을 제공한다. 속성은 `객체.속성명`, 메서드는 `객체.메서드명()`으로 접근한다. `type()`은 자료형을 반환하고 `isinstance()`는 지정 클래스의 인스턴스인지 검사한다.

```python
name = "Good"
print(type(name))
print(isinstance(name, str))
print(name.swapcase())
print(name)
```

```text
<class 'str'>
True
gOOD
Good
```

문자열 메서드의 결과를 출력해도 원본 이름에 연결된 문자열은 바뀌지 않는다. `==`는 값 비교, `is`는 객체 동일성 비교다. 같은 값이 언제나 동일 객체로 저장되는 것은 아니다.

## 2. 시퀀스와 리스트 생성

문자열·리스트·튜플은 순서가 있어 인덱싱과 슬라이싱을 사용할 수 있다. 리스트는 원소를 수정할 수 있고, 문자열·튜플은 불변이다.

```python
items = [10, "Good", True, [100, 200]]
print(len(items))
print(items[1][0])
print(items[-1][-1])
```

```text
4
G
200
```

`items[-1]`은 내부 리스트이고, 그 결과에 다시 `[-1]`을 적용하면 200이다. 리스트는 서로 다른 자료형의 객체에 대한 참조를 저장할 수 있다.

## 3. 리스트 수정·삭제와 슬라이스 대입

```python
nums = [1, 3, 5, 7]
nums[-1] = 9
print(nums)
nums[:3] = [100]
print(nums)
del nums[-1]
print(nums)
```

```text
[1, 3, 5, 9]
[100, 9]
[100]
```

간격 1인 슬라이스 대입은 기존 구간과 새 원소의 개수가 달라도 된다. `nums[::2] = ...` 같은 확장 슬라이스 대입은 선택된 원소 수와 대입할 원소 수가 맞아야 한다.

**실습 주의:** `ex_list_03.py` 마지막의 `ldata[len(ldata)] = 100`은 의도적으로 확인하는 IndexError 사례다. 마지막 유효 인덱스는 len-1이며, 새 원소 추가는 append를 쓴다.

## 4. append·insert·extend

```python
nums = [1, 2]
nums.append([3, 4])
print(nums)
nums = [1, 2]
nums.extend([3, 4])
nums.insert(1, 99)
print(nums)
```

```text
[1, 2, [3, 4]]
[1, 99, 2, 3, 4]
```

| 메서드 | 동작 |
|---|---|
| append(x) | x 자체를 끝에 한 원소로 추가 |
| insert(i, x) | 인덱스 i 위치에 x 삽입 |
| extend(iterable) | 반복 가능한 데이터에서 원소를 꺼내 차례로 추가 |

세 메서드 모두 리스트를 직접 변경하고 None을 반환한다. `nums = nums.extend(...)`로 쓰면 nums가 None이 된다. `+`와 `*`는 연결·반복한 새 리스트를 만든다.

## 5. sort와 sorted, reverse

```python
nums = [3, 1, 2]
result = sorted(nums)
print(nums, result)
print(nums.sort())
print(nums)
nums.reverse()
print(nums)
```

```text
[3, 1, 2] [1, 2, 3]
None
[1, 2, 3]
[3, 2, 1]
```

sort는 원본 리스트를 정렬하고 None을 반환한다. sorted는 원본을 유지하고 새 리스트를 반환하며 문자열·튜플에도 사용할 수 있다. 둘 다 reverse=True로 내림차순 정렬한다. reverse는 현재 순서를 뒤집는 것으로 정렬과 다르다. 숫자와 문자열처럼 서로 순서 비교가 안 되는 원소가 섞이면 일반적인 정렬에서 TypeError가 날 수 있다.

## 6. remove와 pop

```python
nums = [10, 20, 10]
nums.remove(10)
print(nums)
value = nums.pop(0)
print(value, nums)
```

```text
[20, 10]
20 [10]
```

remove는 값으로 찾아 처음 한 개를 제거한다. 값이 없으면 ValueError다. pop은 인덱스로 꺼내며 반환값이 있고, 인덱스를 생략하면 마지막 원소를 꺼낸다. 빈 리스트에서 pop하거나 잘못된 인덱스를 쓰면 IndexError다.

## 7. 대입·얕은 복사·깊은 복사

```python
import copy

original = [1, [2, 3]]
alias = original
shallow = original.copy()
deep = copy.deepcopy(original)
original[0] = 9
original[1][0] = 8
print(alias)
print(shallow)
print(deep)
```

```text
[9, [8, 3]]
[1, [8, 3]]
[1, [2, 3]]
```

| 방법 | 바깥 리스트 | 내부 리스트 |
|---|---|---|
| 대입 | 같은 객체 | 같은 객체 |
| copy() | 새 객체 | 참조 공유 |
| deepcopy() | 새 객체 | 이 예제에서는 독립적으로 복사 |

얕은 복사는 중첩된 리스트까지 독립시키지 않는다. 내부 원소 수정과 바깥 원소 재할당을 구분한다.

## 8. 튜플과 패킹·언패킹

```python
point = 3, -5
x, y = point
print(point)
print(x, y)
print((-x, -y))
print(type((3,)))
print(type((3)))
```

```text
(3, -5)
3 -5
(-3, 5)
<class 'tuple'>
<class 'int'>
```

여러 값을 하나의 튜플로 묶는 것은 패킹, 각 값을 변수에 나누는 것은 언패킹이다. 튜플을 만드는 핵심은 쉼표다. 일반 언패킹은 변수 수와 원소 수가 맞아야 한다. `_`는 무시할 값에 쓰는 관례일 뿐, 특별한 문법은 아니다.

튜플 자체의 원소 참조는 바꿀 수 없다. 단, 튜플 안에 리스트가 있으면 그 내부 리스트는 변경될 수 있다. 튜플 값 변경이 필요하면 list로 변환·수정한 뒤 새 tuple을 만든다.

## 9. 시퀀스 형 변환

```python
text = "ABC"
print(list(text))
print(tuple(text))
letters = ["A", "B", "C"]
print(str(letters))
print("".join(letters))
```

```text
['A', 'B', 'C']
('A', 'B', 'C')
['A', 'B', 'C']
ABC
```

str(list)는 리스트의 표시 문자열을 만든다. 문자를 이어 붙이려면 join을 사용한다. list(str(list))는 원래 리스트 복원이 아니라 대괄호·따옴표까지 문자별로 나눈 결과다.

## 복습

- append와 extend가 다른 이유를 설명한다.
- sort의 반환값과 sorted의 반환값을 구분한다.
- 원소 변경, del, remove, pop의 차이를 설명한다.
- 중첩 리스트에서 얕은 복사의 영향을 예상한다.
- 한 원소 튜플에 쉼표가 필요한 이유를 안다.
- 실습 코드의 의도적인 오류를 일반적인 구현 방식과 구분한다.

## 실습 원문

아래에는 HW를 제외한 현재 실습 원문을 제공한다. 주석의 일반화나 의도적 오류는 위 해설을 기준으로 이해한다.

<!-- DAY02_SOURCE_START -->

### ex_casting.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type Casting (형변환)
# - list() <=> tuple()
# - list() <=> str()
# - str() <=> tuple()
# -------------------------------------------------------------
msg = "Christmas"
lmsg = list(msg)
tmsg = tuple(msg)
print(f'msg => {msg},   lmsg => {lmsg},    tmsg => {tmsg}')

msg2= str(lmsg)
lmsg2 = list(msg2)
tmsg2 = tuple(msg2)
print(f'msg2 => {msg2},   lmsg2 => {lmsg2},    tmsg2 => {tmsg2}')
```

### ex_list_01.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1)
# - 특징 : 여러개 다양한 자료형 데이터 한개 변수 저장
#         요소를 식별하기 위해 번호 부여 -> 순서
# - 문법 : [데이터1, 데이터2, ..... , 데이터n]
#       list([데이터1,...데이터n])
# -------------------------------------------------------------
# List 인스턴스 즉, 객체 생성
# -------------------------------------------------------------
# 리스트 타입, 원소 개수, 데이터 출력
ldata = []
print(f'ldata type: {type(ldata)}, 원소 개수 : {len(ldata)}개, 데이터 : {ldata}')

ldata = [9, 0.3, 'abc', True]
print(f'ldata type: {type(ldata)}, 원소 개수 : {len(ldata)}개, 데이터 : {ldata}')

ldata = list()
print(f'ldata type: {type(ldata)}, 원소 개수 : {len(ldata)}개, 데이터 : {ldata}')

ldata = list([9, 0.3, 'abc', True])
print(f'ldata type: {type(ldata)}, 원소 개수 : {len(ldata)}개, 데이터 : {ldata}')

# 리스트는 원소 객체의 주소[참조]를 차례로 저장 - 원소 하나당 주소 1칸 - 다른 타입도 저장 가능
# nums[0] = 99 → 0번 칸의 주소만 새 객체로 바뀜
nums = [10, 20, 30]
```

### ex_list_02.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1) List
# - 원소 접근 : 변수명[인덱스]
# -------------------------------------------------------------
# 리스트 타입, 원소 개수, 데이터 출력
# -------------------------------------------------------------
ldata = [1, 3, 5, 7, "Good", [True, False, 'F',[100, 200]]]
#        0  1  2  3   4       5 
#      - 6  5  4  3   2       1

print(f'2번 원소 : {ldata[2]}') 
print(f'마지막 원소 : {ldata[-1]}')

print(f'"G"만 출력 : {ldata[4][0]}')
print(f'"첫번째 False"만 출력 : {ldata[5]}, {ldata[5][1]}')
print(f'마지막 원소(200) : {ldata[5][3][1]}, {ldata[-1][-1][-1]}')

# ldata[5] => [True, False, 'F',[100, 200]]
# ldata[5][3] => [100, 200]
# ldata[5][3][1] => 200
```

### ex_list_03.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1) List
# - 원소 변경 / 삭제
# -------------------------------------------------------------
# 원소 변경
# -------------------------------------------------------------
ldata = [1, 3, 5, 7, 9, 11]

# => 1개 원소 변경 변수명[인덱스] = 새로운 값
# => 슬라이싱 : 갯수 일치하지 않아도 됨
ldata[-1] = 17
print(f'ldata => {ldata}')

# => 연속된 여러개 원소 변경 : 변수명[시작인덱스: 끝인덱스 + 1] = [new,new,new...]
ldata[0:3] = [11, 33, 55]
print(f'ldata => {ldata}')

ldata[0:3] = [100]
print(f'ldata => {ldata}')

ldata[0:3] = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
print(f'ldata => {ldata}')
# -------------------------------------------------------------
# 원소 삭제
# -------------------------------------------------------------
ldata[0:3] = []
print(f'ldata => {ldata}')

del ldata[-1]
print(f'ldata => {ldata}')
# -------------------------------------------------------------
# 원소 추가 => 메서드 제공
# -------------------------------------------------------------
# 원소 개수 len() => 예 ) 3개 => 인덱스 0 ~ 2
ldata[len(ldata)] = 100

# 인덱스 => 데이터 존재하면 그 데이터에 번호를 부여!
#          데이터가 없으면 인덱스 X
#          Index out of range Error
```

### ex_list_04.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1) List
# - 원소 변경 / 삭제
# -------------------------------------------------------------
# (1) 원소 추가 : append(), insert()
# -------------------------------------------------------------
ldata = [1, 3, 5, 7, 9, 11]

ldata.append(100)
print(f'ldata => {ldata}')

ldata.insert(1, 200)
print(f'ldata => {ldata}')
# -------------------------------------------------------------
# (2) 원소 확장 : extend(), 덧셈(+), 곱셈(*) 연산자
# -------------------------------------------------------------
print(f"리스트 확장 : {ldata} + {ldata} = {ldata + ldata}")
print(f"리스트 확장 : {ldata} * {2} = {ldata * 2}")
print(f"리스트 확장 : {ldata}.extend({ldata}) = {ldata.extend(ldata)}\n{ldata}")
# -------------------------------------------------------------
# (3) 원소 정렬 : sort(,reverse = False)
# -------------------------------------------------------------
ldata.sort() # => none 저장 list
print(f'정렬 후 : {ldata}')
ldata.reverse() # => none 저장 list
print(f'역순 후 : {ldata}')
# -------------------------------------------------------------
# (4) 원소 제거 : remove(값), pop(index), del
# -------------------------------------------------------------
ldata.remove(100) # 젤 먼저 발견된 원소 하나만 제거
print(ldata)

val = ldata.pop(0) # 마지막 원소 또는 지정 인덱스 원소 당겨오기
print(ldata,'\n',val)
```

### ex_list_05.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1) List
# - 정렬 관련 내장 함수 및 정렬 메서드
# -------------------------------------------------------------
# (1) 원소 추가 : sorted() - 오름차순 : 작은 값 -> 큰 값
# -------------------------------------------------------------
ldata = [11, -3, 7, -1, 5]
strdata = "Happy"

# => 컨테이너 타입에서 원소들을 정렬하기
print(f'리스트 ldata   => {sorted(ldata)}')
print(f'문자열 strdata => {sorted(strdata)}')
# 역순 정렬 
print(f'리스트 ldata   => {sorted(ldata, reverse = True)}')
print(f'문자열 strdata => {sorted(strdata, reverse = True)}')

# -------------------------------------------------------------
# (2) 데이터 타입별 전용 함수, 메서드
# -------------------------------------------------------------
## str 타입은 정렬 관련 메서드 없음 -> 내장함수 sorted 사용
## => 원래 str 데이터 변경 안됨 메서드 적용 결과를 반환
strdata.replace('H','h')
## list 타입 정렬 관련 메서드 제공
## => 원래 list 데이터 자체에 메서드 결과 적용
print(ldata.extend([11,22,33]))
ldata.sort()

# -------------------------------------------------------------
# [참고] NoneType => None : 값이 없다
# -------------------------------------------------------------
a = None
b = False
print(f' a => {type(a)}, b => {type(b)}')
```

### ex_list_06.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1) List
# - 리스트 복사하기 & 참조하기
# -------------------------------------------------------------
# (1) 1개의 리스트를 2개의 변수로 참조
# -------------------------------------------------------------
ldata1 = [11, -3, 7, -1, 5]     # 리스트의 주소 저장   
ldata2 = ldata1                 # 리스트의 주소 저장   
print(f'ldata1 => {id(ldata1)}, ldata2 => {id(ldata2)}')

# => ldata1에서 마지막 원소 값을 'A'로 변경
ldata1[-1] = 'A'
print(f'ldata1 => {ldata1}, ldata2 => {ldata2}')
# -------------------------------------------------------------
# (2) 1개의 리스트를 복사본으로 변수에 저장
# -------------------------------------------------------------
ldata3 = ldata1.copy()
print(f'ldata1 => {id(ldata1)}, ldata3 => {id(ldata3)}')
ldata1[0] = True
print(f'ldata1 => {ldata1}, ldata3 => {ldata3}')
```

### ex_list_07.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (1) List
# - 얕은 복사 & 깊은 복사
# -------------------------------------------------------------
# 모듈 로딩 : import 모듈이름 단, 확장자 제외
# 깊은 복사 관련 기능 사용
# -------------------------------------------------------------
import copy

# 리스트 객체 생성
ldata1 = [11, -3, 7, [-1, 5]]       
ldata2 = ldata1.copy()
ldata3 = copy.deepcopy(ldata1)
# 주소 확인 
print(f'ldata1 => {id(ldata1)}, ldata2 => {id(ldata2)}, ldata3 => {id(ldata3)}')

# 원소값 변경
ldata1[0] = 'A'
ldata1[-1][-1] = 'F'
print(f'ldata1 => {ldata1}, ldata2 => {ldata2}, ldata3 => {ldata3}')
```

### ex_object.py

```python
# -------------------------------------------------------------
# 클래스 & 객체 - 속성과 메서드 접근방법
# -문법 : 변수명.속성명      데이터.속성명
#        변수명.메서드명()   데이터.메서드명
#--------------------------------------------------------------
## 변수 = 데이터 주소 저장. 해당 데이터를 계속 사용시 
name = "Good"

## 변수를 사용한 데이터 사용
## type(객체변수/데이터) : 어떤 데이터 타입인지 반환
print(name, type(name), name.swapcase())
## isinstance(객체변수/데이터 , 클래스이름) : 해당 클래스로 생성된 인스턴스인지 체크
print( isinstance(name, str) , isinstance(name, int) )

# ------------------------------------------------------------
# 다시 사용하지 않을 데이터 => 주소를 저장할 필요 없음
print( "마징가", type("마징가"), "마징가".find("가"), str("마징가").find("가"))

# ------------------------------------------------------------
# 동일한 데이터의 주소를 여러개의 변수가 참조 가능
# => 동일 데이터가 힙에 존재하면 다시 생성 X 
# ------------------------------------------------------------
data1 = 2027
data2 = 2027
data3 = 2027
print(f"data1 id : {id(data1)}, data2 id : {id(data2)}, data3 id : {id(data3)}")

## 객체 비교 연산자 : is
print(f"data1 is data2 : {data1 is data2}")

data2 = "Good"
print(f"data1 is data2 : {data1 is data2}")
```

### ex_pack_unpack.py

```python
# -------------------------------------------------------------
# - 팩킹 / 언팩킹
# - 팩 킹  : [], (), "" 기호안에 여러개 데이터를 묶어서 1개 변수로 사용
# - 언팩킹 : 원소 개수 만큼 변수에 원소 순서대로 저장
# -------------------------------------------------------------
## 팩킹방식 ----------------------------------------------------
msg = ["Christmas", "1225"]
local = '053', '대구'
## 언팩킹방식 : 변수 개수와 데이터 개수를 동일하게 해야 함
day, momthday = ["Christmas", "1225"]
phone, name = "053", "대구"
year, _, _ = 2026, 12, 25  # 

numList = []
cnt = 0
numList, cnt = [], 0

print("팩킹", msg[0], local[-1])
print("언팩킹", day, year, phone, name)
```

### ex_sequence.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type
# - 특징 : 여러개 다양한 자료형 데이터 한개 변수 저장
#         요소를 식별하기 위해 번호 부여 -> 순서
#         list turple str
# -------------------------------------------------------------
# 내장 함수
# -------------------------------------------------------------
msg = "Good Luck"

# max() min() sorted() : 인덱스 단위로 비교
#                        str 타입의 경우 코드값 비교
print(f'{msg} => 최대값 : {max(msg)} - {ord(max(msg))}, 최소값 : {min(msg)} - {ord(min(msg))}')

# sorted() : 정렬 후 리스트로 반환
# 오름차순으로 정렬(작=>큰)
print(f'{msg} 정렬 => 정렬 : {sorted(msg)}')
# 내림차순 정렬(큰=>)
print(f'{msg} 정렬 => 정렬 : {sorted(msg, reverse=True)}')

# sum() : 수치 데이터로 구성된 타입만 가능

# -------------------------------------------------------------
# 내장 명령어
# -------------------------------------------------------------
# 원소/변수명 삭제 명령어 - del
# 형식 : del 데이터,원소,변수명
#       del(데이터,원소,변수명)

# => 공백을 삭제하기
idx = msg.find(' ')
# str type은 불변타입 -> 추가 삭제 수정이 불가
# del(msg[idx])
# print(f'msg => {msg}, idx =>{idx}')
```

### ex_tuple_01.py

```python
# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type - (2) Tuple
# - 특징 : 저장 후 변경(추가 수정 삭제) 불가함
# - 사용 : 변경하면 안 되는 데이터 저장 시 사용
# - count, index 메서드만 사용 가능
# - 변경되면 안 되는 데이터
# -------------------------------------------------------------
# tuple 객체 사용
# - 형식 : 변수명 = (데이터1, 데이터2, 데이터3)
#         변수명 = 데이터1, 데이터2, 데이터3
#         변수명 = (데이터1,)
#         변수명 = 데이터1,
# => 지역 번호, 지역명 저장
local = ('053', '대구')
local = '053', '대구'
gender1 = '남',
gender2 = '남'
print(f'local => {type(local)}, {len(local)}개, {local}')
print(f'gender1 => {type(gender1)}, {len(gender1)}개, {gender1}')
print(f'gender2 => {type(gender2)}, {len(gender2)}개, {gender2}')

# => 원소 읽기 : 변수명[인덱스] => 시작:끝:간격
print(f'local => {local[0]},{local[-1]}')
print(f'local => {local[0:1]}')

# => 순서있는 데이터 타입의 공통 특징 : 연산자(+, *, in, not in)
print(local + local) # tuple
print(local*3)
print('053' in local, '0' in local)

# => 변경 : 추가/삭제/수정 => 불가
# local[0] = 100 / del local[0] => Error

# => List 형변환 후 처리 => tuple로 형변환 
# 대구 => 최강대구
local = list(local)
local[-1] = '최강대구'

local = tuple(local)
print(local)
```

---

<!-- DAY_REVIEW_START -->

# 준비교육 DAY02 — 입력·출력·파일 저장

최종 보완: 2026-11-30. 현재 폴더의 수업 코드와 대화에서 복습한 내용을 기준으로 정리했습니다.

## 학습 목표

문자열로 입력받은 데이터를 변환하고, 출력 형식을 지정해 화면이나 파일에 기록합니다.

## 개념과 코드 따라 하기

### 입력 후 정수 변환

실습에서는 input()으로 받습니다. 아래는 같은 입력값을 고정해 계산 흐름을 확인하는 예제입니다.

```python
first, second = '7', '3'
print(f'문자열 연결: {first + second}')
print(f'숫자 덧셈: {int(first) + int(second)}')
```

**실행 결과**

```text
문자열 연결: 73
숫자 덧셈: 10
```

### sep와 end

sep는 여러 출력값 사이에, end는 출력 마지막에 들어갑니다.

```python
print('A', 'B', sep='*')
print('A', 'B', sep='', end='★')
print('다음 출력')
```

**실행 결과**

```text
A*B
AB★다음 출력
```

### 세 가지 문자열 서식

f-string은 중괄호 안의 식을 계산합니다. 일반 문자열의 중괄호는 글자 그대로입니다.

```python
year, month, day = 2026, 11, 18
print('오늘은 %s년 %s월 %s일입니다.' % (year, month, day))
print('오늘은 {}년 {}월 {}일입니다.'.format(year, month, day))
print(f'오늘은 {year}년 {month}월 {day}일입니다.')
print('year = {year}')
```

**실행 결과**

```text
오늘은 2026년 11월 18일입니다.
오늘은 2026년 11월 18일입니다.
오늘은 2026년 11월 18일입니다.
year = {year}
```

## 자주 쓰는 문법 정리

| 기능 | 문법 | 주의점 |
|---|---|---|
| 입력 | `input("이름: ")` | 반환값은 str |
| 정수 변환 | `int("20")` | 숫자가 아니면 ValueError |
| 화면 출력 | `print(f"{name}")` | 기본적으로 줄 바꿈 |
| 파일 쓰기 | `file.write(text)` | 줄 바꿈을 직접 넣음 |
| 파일 열기 | `open(path, "w", encoding="utf-8")` | w는 기존 내용 덮어쓰기 |

## 실습할 때 주의할 점

아래는 자기소개 저장 실습을 정리한 코드입니다. 실행하면 현재 작업 폴더에 파일을 만듭니다. `with`는 파일 닫기를 자동으로 처리하는 보완 문법입니다.

```python
name = input("이름: ")
major = input("전공: ")
with open("intro.txt", "w", encoding="utf-8") as myfile:
    myfile.write(f"저의 이름은 {name}입니다.\n")
    myfile.write(f"저는 {major}을 전공했습니다.\n")
```

동일한 값이 언제나 같은 객체로 저장되는 것은 아닙니다. 값은 `==`, 객체 동일성은 `is`로 비교합니다. `id()`는 객체 식별값이며 메모리 주소처럼 해석하는 것은 CPython 구현에 관한 설명입니다.

## 스스로 복습하기

- **질문:** input으로 20을 입력하면 int인가?
  **확인:** str입니다. 계산하려면 int()로 변환합니다.
- **질문:** write가 자동으로 줄을 바꾸는가?
  **확인:** 아닙니다. 문자열 끝에 \n을 넣습니다.

## 작성한 코드 찾아보기

- [ex_casting.py](ex_casting.py)
- [ex_input01.py](ex_input01.py)
- [ex_list_01.py](ex_list_01.py)
- [ex_list_02.py](ex_list_02.py)
- [ex_list_03.py](ex_list_03.py)
- [ex_list_04.py](ex_list_04.py)
- [ex_list_05.py](ex_list_05.py)
- [ex_list_06.py](ex_list_06.py)
- [ex_list_07.py](ex_list_07.py)
- [ex_object.py](ex_object.py)
- [ex_pack_unpack.py](ex_pack_unpack.py)
- [ex_print01.py](ex_print01.py)
- [ex_print02.py](ex_print02.py)
- [ex_print03.py](ex_print03.py)
- [ex_print_input.py](ex_print_input.py)
- [ex_sequence.py](ex_sequence.py)
- [ex_tuple_01.py](ex_tuple_01.py)
- [ex_var01.py](ex_var01.py)
- [ex_var02.py](ex_var02.py)

<!-- DAY_REVIEW_END -->
