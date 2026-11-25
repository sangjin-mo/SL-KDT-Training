# 자료형별 메서드·내장함수 정리표

정리일: 2026-11-25. 기준: PYTHON_Programming.pdf에서 확인한 자료형·메서드 설명, DAY04/ex_str_01~06.py 및 DAY02/ex_object.py, ex_sequence.py, ex_list_01~07.py, ex_tuple_01.py, ex_casting.py, ex_pack_unpack.py.

딕셔너리·집합 등 현재 실습 코드 범위 밖의 자료형과 HW 풀이는 제외했다.

## 1. 내장함수와 메서드 구분

```python
print(len("Good"))          # 내장함수: 함수(데이터)
print("Good".upper())       # 메서드: 데이터.메서드()
```

```text
4
GOOD
```

## 2. 자료형 특징

| 자료형 | 생성 | 특징 | 원소 참조 변경 |
|---|---|---|---|
| str | `"Good"` | 문자들의 시퀀스 | 불가 |
| list | `[10, "Good", True]` | 다양한 객체의 참조를 순서대로 저장 | 가능 |
| tuple | `(10, 20)` 또는 `10, 20` | 원소 참조가 고정된 시퀀스 | 불가 |

튜플 안에 리스트가 있으면 그 내부 리스트는 수정될 수 있다. 한 원소 튜플은 `(10,)`처럼 쉼표가 필요하다.

## 3. 공통 내장함수

| 함수 | 기능 | 예시 | 결과 |
|---|---|---|---|
| type | 자료형 반환 | `type([10, 20])` | `<class 'list'>` |
| isinstance | 지정 클래스의 객체인지 검사 | `isinstance("Good", str)` | True |
| id | 객체 식별값 확인 | `id(data)` | 실행과 객체에 따라 달라지는 정수 |
| len | 원소 개수 | `len("Good Luck")` | 9 |
| sum | 숫자 원소 합계 | `sum([10, 20, 30])` | 60 |
| min | 최소 원소 | `min([3, 1, 2])` | 1 |
| max | 최대 원소 | `max((3, 1, 2))` | 3 |
| sorted | 정렬된 새 리스트 | `sorted((3, 1, 2))` | `[1, 2, 3]` |
| sorted, reverse=True | 내림차순 새 리스트 | `sorted([3, 1, 2], reverse=True)` | `[3, 2, 1]` |

문자열은 유니코드 코드 포인트 순서로 비교한다. `min("Good")`는 G, `max("Good")`는 o, `sorted("Good")`는 `['G', 'd', 'o', 'o']`다. 비교할 수 없는 자료형이 섞이면 정렬이나 최소·최대 계산이 실패할 수 있다.

## 4. 문자열 메서드

문자열은 불변이다. 변환 결과를 원래 변수에 반영하려면 재할당한다.

| 메서드 | 기능 | 예시 | 결과 |
|---|---|---|---|
| upper | 대문자 변환 | `"Good".upper()` | `'GOOD'` |
| lower | 소문자 변환 | `"Good".lower()` | `'good'` |
| swapcase | 대소문자 반전 | `"Good".swapcase()` | `'gOOD'` |
| find | 첫 위치, 없으면 -1 | `"HappyHappy".find("H")` | 0 |
| find, 시작 지정 | 시작부터 검색 | `"HappyHappy".find("H", 1)` | 5 |
| find, 범위 지정 | 끝 미포함 범위 검색 | `"HappyHappy".find("H", 1, 6)` | 5 |
| index | 첫 위치, 없으면 ValueError | `"HappyHappy".index("ap")` | 1 |
| count | 등장 횟수 | `"banana".count("a")` | 3 |
| replace | 전체 치환 | `"Good Good".replace("G", "g")` | `'good good'` |
| replace, 횟수 지정 | 앞에서 지정 횟수 치환 | `"Good Good".replace("G", "g", 1)` | `'good Good'` |
| split | 공백 문자 기준 분리 | `"Good Luck".split()` | `['Good', 'Luck']` |
| split, 구분자 지정 | 지정 문자열로 분리 | `"Good Luck".split("L")` | `['Good ', 'uck']` |
| join | 구분자로 문자열들 연결 | `"*".join(["Good", "Luck"])` | `'Good*Luck'` |
| strip | 양 끝 공백 제거 | `"  Good  ".strip()` | `'Good'` |
| lstrip | 왼쪽 공백 제거 | `"  Good  ".lstrip()` | `'Good  '` |
| rstrip | 오른쪽 공백 제거 | `"  Good  ".rstrip()` | `'  Good'` |

```python
msg = "Good"
msg.upper()
print(msg)
msg = msg.upper()
print(msg)
```

```text
Good
GOOD
```

### 문자열 검사

| 메서드 | 조건 | 예시 | 결과 |
|---|---|---|---|
| isdecimal | 십진 숫자 문자 | `"261123".isdecimal()` | True |
| isdigit | 위 첨자 등까지 포함한 숫자 문자 | `"²".isdigit()` | True |
| isnumeric | 분수 등을 포함한 더 넓은 숫자 문자 | `"½".isnumeric()` | True |
| isalpha | 한글·영문 등 알파벳 문자 | `"오늘은좋은날".isalpha()` | True |
| isalnum | 문자 또는 숫자 | `"Python3".isalnum()` | True |

위 검사는 빈 문자열에서 False다. 공백·부호·소수점은 숫자 검사에서 허용되지 않는다. isnumeric이 True여도 int로 변환 가능한 것은 아니다.

### strip 인수 주의

strip 계열의 인수는 부분 문자열이 아니라 제거할 문자들의 집합이다.

```python
print("info.txt".rstrip(".txt"))
print("text.txt".rstrip(".txt"))
print("text.txt".removesuffix(".txt"))
```

```text
info
te
text
```

removesuffix는 실습의 rstrip 위험을 설명하기 위한 보완 메서드다. 정확한 접미사를 제거하며 Python 3.9 이상에서 제공된다.

## 5. 리스트 메서드

아래 각 행은 `nums = [3, 1, 2]`에서 독립적으로 시작한다.

| 메서드 | 기능 | 예시 | 실행 후 nums | 반환값 |
|---|---|---|---|---|
| append | 한 원소 추가 | `nums.append(9)` | `[3, 1, 2, 9]` | None |
| insert | 지정 위치 삽입 | `nums.insert(1, 9)` | `[3, 9, 1, 2]` | None |
| extend | 원소들 차례로 추가 | `nums.extend([8, 9])` | `[3, 1, 2, 8, 9]` | None |
| sort | 원본 오름차순 정렬 | `nums.sort()` | `[1, 2, 3]` | None |
| sort, reverse=True | 원본 내림차순 정렬 | `nums.sort(reverse=True)` | `[3, 2, 1]` | None |
| reverse | 현재 순서 반전 | `nums.reverse()` | `[2, 1, 3]` | None |
| remove | 처음 발견한 값 삭제 | `nums.remove(1)` | `[3, 2]` | None |
| pop, 인덱스 지정 | 지정 원소 꺼내기 | `nums.pop(0)` | `[1, 2]` | 3 |
| pop | 마지막 원소 꺼내기 | `nums.pop()` | `[3, 1]` | 2 |
| copy | 얕은 복사 | `nums.copy()` | 변경 없음 | 새 리스트 |

강의자료에 제시된 메서드:

| 메서드 | 기능 | 예시 | 결과 |
|---|---|---|---|
| count | 원소 개수 | `[1, 2, 1].count(1)` | 2 |
| index | 첫 인덱스 | `[10, 20].index(20)` | 1 |
| clear | 전체 원소 삭제 | `nums.clear()` | nums는 `[]`, 반환 None |

remove와 index는 값이 없으면 ValueError다. pop은 빈 리스트나 잘못된 인덱스에서 IndexError다. sort·extend 등의 반환값을 원래 변수에 저장하면 None으로 덮어쓰므로 주의한다.

```python
a = [1, 2]
a.append([3, 4])
print(a)
b = [1, 2]
b.extend([3, 4])
print(b)
```

```text
[1, 2, [3, 4]]
[1, 2, 3, 4]
```

| 비교 | 첫 번째 | 두 번째 |
|---|---|---|
| sort / sorted | 원본 변경, None | 원본 유지, 새 리스트 |
| reverse / 내림차순 정렬 | 현재 순서 반전 | 값의 크기순 정렬 |
| remove / pop | 값으로 삭제 | 인덱스로 꺼내고 반환 |

## 6. 참조·얕은 복사·깊은 복사

| 방법 | 문법 | 바깥 리스트 | 내부 리스트 |
|---|---|---|---|
| 대입 | `b = a` | 동일 객체 | 공유 |
| 얕은 복사 | `b = a.copy()` | 새 객체 | 공유 |
| 깊은 복사 | `b = copy.deepcopy(a)` | 새 객체 | 일반 중첩 리스트도 독립 복사 |

```python
import copy
a = [1, [2, 3]]
b = a.copy()
c = copy.deepcopy(a)
a[1][0] = 99
print(a)
print(b)
print(c)
```

```text
[1, [99, 3]]
[1, [99, 3]]
[1, [2, 3]]
```

deepcopy는 내장함수가 아니라 copy 모듈의 함수다.

## 7. 튜플 기능

| 기능 | 예시 | 결과 |
|---|---|---|
| 한 원소 튜플 | `(10,)` | 쉼표 필요 |
| 인덱싱 | `('053', '대구')[0]` | `'053'` |
| 슬라이싱 | `('053', '대구')[:1]` | `('053',)` |
| 연결 | `(1, 2) + (3,)` | `(1, 2, 3)` |
| 반복 | `(1, 2) * 2` | `(1, 2, 1, 2)` |
| 포함 검사 | `'053' in ('053', '대구')` | True |
| count | `(1, 2, 1).count(1)` | 2 |
| index | `(10, 20).index(20)` | 1 |

튜플에는 append·remove·sort가 없다. 변경이 필요하면 list로 변환해 수정한 뒤 새로운 tuple을 만든다.

```python
local = ('053', '대구')
values = list(local)
values[1] = '최강대구'
local = tuple(values)
print(local)
```

```text
('053', '최강대구')
```

## 8. 형 변환·문자 코드

| 함수 | 기능 | 예시 | 결과 |
|---|---|---|---|
| int | 정수 변환 | `int("123")` | 123 |
| float | 실수 변환 | `float(4)` | 4.0 |
| str | 문자열 표현 생성 | `str(100)` | `'100'` |
| bool | 참·거짓 변환 | `bool(0)` | False |
| list | 리스트 생성 | `list("ABC")` | `['A', 'B', 'C']` |
| tuple | 튜플 생성 | `tuple("ABC")` | `('A', 'B', 'C')` |
| ord | 문자 하나 → 코드 포인트 | `ord("G")` | 71 |
| chr | 코드 포인트 → 문자 | `chr(71)` | `'G'` |
| bin | 정수 → 2진수 문자열 | `bin(71)` | `'0b1000111'` |

bool("0")과 bool("False")는 비어 있지 않은 문자열이므로 True다. ord는 ASCII뿐 아니라 유니코드 문자에 적용한다. str(list)는 원소 연결과 다르다.

```python
letters = ['A', 'B', 'C']
print(str(letters))
print(''.join(letters))
```

```text
['A', 'B', 'C']
ABC
```

## 9. 메서드가 아닌 공통 문법

| 기능 | 사용법 | 결과 |
|---|---|---|
| 인덱싱 | `"Python"[0]` | `'P'` |
| 음수 인덱싱 | `"Python"[-1]` | `'n'` |
| 슬라이싱 | `"Python"[:3]` | `'Pyt'` |
| 간격 지정 | `"Python"[::2]` | `'Pto'` |
| 역순 | `"Python"[::-1]` | `'nohtyP'` |
| 리스트 원소 수정 | `nums[0] = 100` | 원본 변경 |
| 슬라이스 대입 | `nums[:2] = [99]` | 해당 구간 교체 |
| 삭제 | `del nums[0]` | 첫 원소 삭제 |
| 패킹 | `point = 3, -5` | `(3, -5)` |
| 언패킹 | `x, y = (3, -5)` | x=3, y=-5 |

리스트 원소 추가에 `nums[len(nums)] = 값`을 쓰면 IndexError다. append를 사용한다. 슬라이스의 끝 인덱스는 제외된다.

## 복습할 핵심

1. 함수·메서드·연산자 문법을 구분한다.
2. 원본 변경 여부와 반환값을 함께 기억한다.
3. 문자열 변환 결과는 재할당해야 반영된다.
4. 리스트의 sort·append·extend 반환값은 None이다.
5. 튜플은 불변이며, 얕은 복사는 내부 객체를 공유한다.

[DAY02 강의노트로 돌아가기](STUDY_NOTES.md)
