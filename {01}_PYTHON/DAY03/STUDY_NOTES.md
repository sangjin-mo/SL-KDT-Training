<!-- DAY_REVIEW_START -->

# 본 수업 DAY03 — 딕셔너리·집합·range·조건문

최종 보완: 2026-11-30. 현재 폴더의 수업 코드와 대화에서 복습한 내용을 기준으로 정리했습니다.

## 학습 목표

키로 값을 조회하고 집합으로 중복과 공통 원소를 처리하며, 조건에 따라 실행 흐름을 나눕니다.

## 강의 실습에서 문제를 읽는 순서

《DAY02_PYTHON_컨테이너자료형》의 Dict·Set, 《PYTHON_DATATYPE_실습문제_Ⅱ》, 《PYTHON_제어문》의 조건식·조건문을 바탕으로 합니다. 답에 필요한 자료형을 고른 뒤 **입력 분리 → 값 조회 → 조건 판단 → 상태 변경 또는 출력**을 적어 보세요. 아래의 짧은 풀이를 따라 한 뒤 [전체 문제 풀이](#과제연습문제로-복습하기)에서 해당 문항을 찾을 수 있습니다.

| 《PYTHON_DATATYPE_실습문제_Ⅱ》 | 필요한 처리 | 확인 예 |
| --- | --- | --- |
| 1 영어 단어장 | `dict.get(key, 안내문)`으로 미등록 단어 처리 | `book` → 책 |
| 2 점수 등록 | 이름은 키, 점수는 정수로 저장하고 `values()`로 평균 | Tom 90, Jane 80 → 85.0 |
| 3 재고 수정 | `stock.get(name, 0) + qty`로 있는 상품과 새 상품을 함께 처리 | 포도 4 → 포도 항목 추가 |
| 4 글자 빈도 | 글자마다 `counts.get(char, 0) + 1`로 누적 | `banana` → b 1, a 3, n 2 |
| 5 기준 점수 이상 | `items()`에서 과목과 점수를 함께 꺼내고 `>=` 비교 | 90 → 국어와 수학 |
| 6 중복 제거 | `set()`으로 중복 제거 후 `sorted()`로 표시 | `b a c a b` → a, b, c |
| 7 공통 취미 | `&`는 공통, 합집합은 `a.union(b)`, `a - b`는 A만의 취미 | 독서·영화와 영화·게임의 공통은 영화 |
| 8 결석자 | 전체 명단에서 출석 집합 빼기 | Tom과 Lee가 출석 → Jane, Kim 결석 |

### 1~3단계에서 달라진 요구 사항

| 문제집 | 대표 문제 | 풀이의 출발점 |
| --- | --- | --- |
| [연습 1단계](../WORK/work2.py) | 정렬과 통계, 중첩 조건의 놀이기구 탑승 | 자료형의 기본 연산을 사용합니다. 탑승은 키 조건부터 확인하고 통과한 경우에만 나이를 확인합니다. |
| [연습 2단계](../WORK/work3.py) | 학생 명단, 이메일 아이디 가리기, 자판기 | 여러 연산을 연결합니다. 학생 번호는 1부터 입력되므로 범위를 확인한 뒤 `번호 - 1`을 인덱스로 씁니다. |
| [연습 3단계](../WORK/work4.py) | 두 번째로 큰 값, 도서 대출과 반납 | 중복을 제거한 목록과 원본 목록의 역할을 나누고, 조건을 모두 통과한 경우에만 재고를 바꿉니다. |

**1단계 적용.** 입력이 키 130, 나이 8이면 키 조건을 통과한 뒤 나이를 검사해 `보호자 동반`입니다. 입력이 키 110, 나이 12면 키 조건에서 `탑승 불가`가 결정됩니다.

**2단계 적용.** 자판기에서 물이 800원이고 2,000원을 넣었다면 1,200원을 거슬러 줍니다. 500원 단위 몫과 나머지를 구하고, 그 나머지에 100원 단위 몫을 적용합니다.

~~~python
change = 2000 - 800
coins_500, rest = divmod(change, 500)
coins_100 = rest // 100
print(change, coins_500, coins_100)  # 1200 2 2
~~~

없는 메뉴인지 먼저 확인한 뒤 금액을 비교해야 조회 오류를 피할 수 있습니다. 콜라가 1,200원일 때 1,000원을 넣으면 거스름돈 계산 대신 `200원 부족`입니다.

**3단계 적용.** `[5, 9, 3, 9, 5, 1]`에 10을 추가하면 서로 다른 값 중 두 번째로 큰 값은 9입니다. `sorted(set(nums), reverse=True)[1]`로 값을 고르고, `nums.index(9)`와 `nums.count(9)`는 원본에서 구합니다. 결과는 위치 1과 횟수 2입니다. 서로 다른 값이 두 개 미만인 데이터로 확장한다면 인덱싱 전에 개수를 검사합니다.

<details>
<summary>복습 정답 — 자바 0권일 때 대출, 이어서 반납하면?</summary>

대출은 불가하고 재고는 0권입니다. 반납은 완료되고 재고가 1권이 됩니다. 책 이름이 목록에 있는지 확인하고, 대출할 때만 재고가 양수인지 검사합니다.

</details>

## 개념과 코드 따라 하기

### 딕셔너리 조회·추가·수정·삭제

대괄호의 키로 값을 찾습니다. 새 키에 대입하면 추가, 기존 키에 대입하면 수정입니다.

```python
stock = {'김밥': 10, '라면': 5, '우동': 8}
stock['라면'] = stock.get('라면', 0) + 3
print(f'{stock}')
print(f'없는 상품: {stock.get("빵", 0)}')
print(f'삭제된 수량: {stock.pop("김밥")}')
print(f'{stock}')
```

**실행 결과**

```text
{'김밥': 10, '라면': 8, '우동': 8}
없는 상품: 0
삭제된 수량: 10
{'라면': 8, '우동': 8}
```

### 키·값·쌍과 점수 통계

dict 자체를 순회하면 키입니다. 숫자 통계에는 values(), 키와 값의 묶음에는 items()를 사용합니다.

```python
score = {'국어': 90, '영어': 85, '수학': 100}
print(f'{list(score.keys())}')
print(f'{list(score.values())}')
print(f'합계: {sum(score.values())}')
print(f'평균: {sum(score.values()) / len(score):.1f}')
print(f'{list(score.items())}')
```

**실행 결과**

```text
['국어', '영어', '수학']
[90, 85, 100]
합계: 275
평균: 91.7
[('국어', 90), ('영어', 85), ('수학', 100)]
```

### 집합으로 결석자 찾기

집합은 중복을 없애고 집합 연산을 제공합니다. 정렬된 출력은 sorted로 만듭니다.

```python
members = {'Tom', 'Jane', 'Lee', 'Kim'}
attended = {'Tom', 'Lee'}
absent = members - attended
print(f'{sorted(absent)}')
print(f'결석 {len(absent)}명' if absent else '전원 출석')
a, b = {1, 2}, {2, 3}
print(f'교집합: {sorted(a & b)}')
print(f'합집합: {sorted(a | b)}')
print(f'대칭차집합: {sorted(a ^ b)}')
```

**실행 결과**

```text
['Jane', 'Kim']
결석 2명
교집합: [2]
합집합: [1, 2, 3]
대칭차집합: [1, 3]
```

### range도 인덱싱과 슬라이싱 가능

range는 숫자 리스트 전체를 미리 저장하지 않는 불변 시퀀스입니다. 리스트 모양으로 보여줄 때 list로 변환합니다.

```python
r = range(10, 101, 10)
print(f'{r[0]}, {r[-1]}, {len(r)}')
print(f'{list(r[2:5])}')
print(f'{50 in r}, {55 in r}')
```

**실행 결과**

```text
10, 100, 10
[30, 40, 50]
True, False
```

### 범위 검사와 다중 조건

조건은 위에서부터 검사하며 처음 참인 분기 하나를 실행합니다. 잘못된 범위를 먼저 걸러냅니다.

```python
score = 83
if not 0 <= score <= 100:
    print('잘못된 점수')
elif score >= 90:
    print('A')
elif score >= 80:
    print('B')
else:
    print('80점 미만')
num = 13
result = '홀수' if num % 2 else '짝수'
print(f'{num} 은(는) {result}')
```

**실행 결과**

```text
B
13 은(는) 홀수
```

### 중첩 조건으로 재고 확인 후 주문

상품 존재 여부를 먼저 확인해야 없는 키를 조회하는 오류를 피합니다. 주문 완료 시 실제 재고도 변경합니다.

```python
stock = {'김밥': 10, '라면': 5, '우동': 8}
product, quantity = '라면', 3
if product not in stock:
    print('없는 상품')
elif quantity <= 0:
    print('수량은 1 이상')
elif stock[product] >= quantity:
    stock[product] -= quantity
    print(f'주문 완료 (남은 재고 {stock[product]})')
else:
    print('재고 부족')
```

**실행 결과**

```text
주문 완료 (남은 재고 2)
```

## 자주 쓰는 문법 정리

| 자료형 | 자주 쓰는 문법 | 의미 |
|---|---|---|
| dict | `d[k]`, `d.get(k, 기본값)` | 값 조회 |
| dict | `keys()`, `values()`, `items()` | 키·값·쌍의 뷰 |
| dict | `update({k: v})`, `pop(k)` | 갱신·꺼내며 삭제 |
| set | `add(x)`, `update(xs)` | 추가 |
| set | `remove(x)`, `discard(x)` | 삭제 / 없으면 오류 없음 |
| set | `&`, `|`, `-`, `^` | 교집합·합집합·차집합·대칭차집합 |
| range | `range(start, stop, step)` | stop 제외 |
| 조건문 | `if`, `elif`, `else` | 조건에 따른 실행 |

## 실습할 때 주의할 점

`stock(product)`는 함수 호출이므로 오류입니다. `stock[product]`로 조회합니다. `values()`를 `value()`로 쓰지 않습니다. `set.pop()`은 임의의 원소를 꺼내므로 “앞에서부터 삭제”라는 주석을 믿으면 안 됩니다. dict 키와 set 원소는 해시 가능해야 하며, 리스트를 포함한 튜플도 사용할 수 없습니다. `1`, `True`, `1.0`은 같은 키·원소로 취급될 수 있습니다.

`isdecimal() or isalpha()`는 영문·숫자가 섞인 python3을 통과시키지 못합니다. 영문·숫자만은 `user_id.isascii() and user_id.isalnum()`으로 검사합니다. `.isdecimal`처럼 괄호를 빼면 검사 결과가 아니라 메서드 자체입니다. 세 수의 최댓값은 동점도 고려해 현재 최댓값과 차례대로 비교합니다. `n / 100 > 0`은 자릿수 검사로 사용할 수 없으며 `n >= 100`을 씁니다.

## 스스로 복습하기

- **질문:** menu in price는 키와 값 중 무엇을 검사하는가?
  **확인:** 키입니다. 값 검사는 price.values()에 합니다.
- **질문:** s={}는 빈 집합인가?
  **확인:** 빈 dict입니다. 빈 집합은 set()입니다.
- **질문:** 합집합 연산자는 ^인가?
  **확인:** |입니다. ^는 양쪽에 공통으로 있는 원소를 제외합니다.
- **질문:** 조건부 표현식은 어디에 쓰는가?
  **확인:** 간단한 조건으로 값을 골라 대입할 때 사용합니다. 복잡한 분기는 if/elif로 풉니다.

## 작성한 코드 찾아보기

- [ex_dict_01.py](ex_dict_01.py)
- [ex_dict_02.py](ex_dict_02.py)
- [ex_dict_03.py](ex_dict_03.py)
- [ex_dict_04.py](ex_dict_04.py)
- [ex_dict_05.py](ex_dict_05.py)
- [ex_DictSet.py](ex_DictSet.py)
- [ex_if_01.py](ex_if_01.py)
- [ex_if_02.py](ex_if_02.py)
- [ex_if_03.py](ex_if_03.py)
- [ex_if_04.py](ex_if_04.py)
- [ex_if_Problem.py](ex_if_Problem.py)
- [ex_range.py](ex_range.py)
- [ex_set_01.py](ex_set_01.py)
- [ex_set_02.py](ex_set_02.py)
- [ex_set_03.py](ex_set_03.py)

## 수업 코드 원문

원문에는 학습 중 작성한 오류나 미완성 부분이 있을 수 있습니다. 위 해설의 수정 사항과 비교하며 읽습니다. 일반 수업 코드 원문입니다. 과제와 학생용 문제는 아래의 「과제·연습문제로 복습하기」에 별도로 정리했습니다.

<details>
<summary>ex_dict_01.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 맵핑 자료형 - Dict
# - 특징 : 
# - 문법 : 
# ------------------------------------------------------------------
# 5과목 중간고사 점수를 input으로 입력을 받아 jumsu 변수에 저장

# (1) 5과목 점수 저장용 리스트 변수 선언 사용자로부터 점수 입력 받기
jumsu = []


# (2) 입력 받은 점수 jumsu에 저장
# score 형변환 str => int
score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

score = input("점수 입력: ")
jumsu.append(int(score))

# (3) 저장된 점수 출력 & 합계 & 평균 
# sum() , sum()/len()
print(f'jumsu : {jumsu}, sum : {sum(jumsu)}, avg : {sum(jumsu)/len(jumsu)}')

# ------------------------------------------------------------------------------
# DICT
jumsuDict = {'국어': 98, '체육': 100, '과학': 81}    # 키 : 값
```

</details>

<details>
<summary>ex_dict_02.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 맵핑 자료형 - Dict
# - 특징 : 키와 값의 묶음 단위를 원소로 하는 자료형
# - 문법 : 별도의 인덱스 없이 키로 값을 찾음 
# - 문법 : {키1:값1, 키2:값2, ...}
# ------------------------------------------------------------------
# 다양한 Dict 생성
# ------------------------------------------------------------------
data = {} # 빈 딕셔너리 생성
print(f'data type : {type(data)}, 원소 개수 : {len(data)}개, 데이터 : {data}')

# => 다양한 원소 저장 Dict
data = {1: "GOOD", 5.9: "Happy", "NAME": 100, True: 9} # 빈 딕셔너리 생성
print(f'data type : {type(data)}, 원소 개수 : {len(data)}개, 데이터 : {data}')

# => 다양한 원소 저장 Dict => 키는 바뀌면 안되는 tuple 사용
# => Key는 변경 불가능한 타입으로 사용
data = {("홍길동","남"): "컴공", ("마징가","남"): "간호학", ("베트맨","남"): "기계", ("홍길동","여"): "전자"} # 
print(f'data type : {type(data)}, 원소 개수 : {len(data)}개, 데이터 : {data}')
```

</details>

<details>
<summary>ex_dict_03.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 맵핑 자료형 - Dict
# - 특징 : 키와 값의 묶음 단위를 원소로 하는 자료형
# - 문법 : 별도의 인덱스 없이 키로 값을 찾음 
# - 문법 : {키1:값1, 키2:값2, ...}
# ------------------------------------------------------------------
# Dict 에서 원소 읽기 / 변경 / 추가 / 삭제
# ------------------------------------------------------------------
# => 사람에 대한 정보 저장 : 이름, 성별, 지역, 전공, 키, 몸무게
personDict = {'name':'홍길동', 'gender':'남', 'local': '대구', 'major':'무용', 'h':178, 'w':70}

# ------------------------------------------------------------------
# => 원소 읽기: 변수명[키] => 키에 맵핑된 값 추출
# ------------------------------------------------------------------
print(f'이름? {personDict["name"]}')
print(f'전공? {personDict["major"]}')
print(f'키? {personDict["h"]}')
# => 존재하지 않는 Key => KeyError 발생
# ------------------------------------------------------------------

# ------------------------------------------------------------------
# => 원소 변경: 변수명[키] => 새로운 값
# ------------------------------------------------------------------
personDict['name'] = '마징가' 
personDict['major'] = '음악'

# ------------------------------------------------------------------
# => 원소 추가: 변수명[키] => 값
# ------------------------------------------------------------------
personDict['score'] = 4.2
personDict['phone'] = '010-1111-1111'
print(f'personDict : {personDict}')

# ------------------------------------------------------------------
# => 원소 삭제: del 변수명[키] / del(변수명[키])
# ------------------------------------------------------------------
del personDict['h']
del personDict['w']
print(f'personDict : {personDict}')
```

</details>

<details>
<summary>ex_dict_04.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 맵핑 자료형 - Dict
# - 특징 : 키와 값의 묶음 단위를 원소로 하는 자료형
# - 문법 : 별도의 인덱스 없이 키로 값을 찾음 
# - 문법 : {키1:값1, 키2:값2, ...}
# ------------------------------------------------------------------
# Dict 전용 함수 메서드
# ------------------------------------------------------------------
# => 사람에 대한 정보 저장 : 이름, 성별, 지역, 전공, 키, 몸무게
personDict = {'name':'홍길동', 'gender':'남', 'local': '대구', 'major':'경영', 'h':178, 'w':70}

# ------------------------------------------------------------------
# => Dict에서 원소들 추출 관련 메서드
# ------------------------------------------------------------------
print(f'이름? {personDict["name"]}')
print(f'전공? {personDict["major"]}')
print(f'키? {personDict["h"]}')
# => 존재하지 않는 Key => KeyError 발생
# ------------------------------------------------------------------
## - 키만 추출
keys = personDict.keys()
print(f'keys => {keys}, {type(keys)}')
## - 값만 추출
valus = personDict.values()
print(f'valus => {valus}, {type(valus)}')
## - (키,값) 묶음 추출
items = personDict.items()
print(f'items => {items}, {type(items)}')
# ------------------------------------------------------------------
# => Dict에서 값 읽기 메서드
# ------------------------------------------------------------------
# => 전공 추출
print(personDict['major'], personDict.get('major'))
# => 존재하지 않는 키의 값 추출
print( personDict.get('m'),personDict.get('m',"존재하지 않는 키입니다."))
# ------------------------------------------------------------------
# => Dict에서 (키:값) 원소 추가 : update() 여러개 추가 및 변경 가능함
# ------------------------------------------------------------------
# => 전화번호, 점수, 이메일
# personDict['phone'] = '010-1111-2222'
# personDict['score'] = 4.3
# personDict['email'] = 'hong@gmail.com'
# -> 키 : 문자열만 가능 ' ', " " 하지 않음 => 파라미터 이름
personDict.update(phone='010-1111-2222', score = 4.3, email = 'hong@gmail.com', major = '한국무용')
print(personDict)
# ------------------------------------------------------------------
# => Dict에서 모든 원소 지우기 => 빈 dict : clear()
# ------------------------------------------------------------------
personDict.clear()
print(personDict)
```

</details>

<details>
<summary>ex_dict_05.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 맵핑 자료형 - Dict
# - 특징 : 키와 값의 묶음 단위를 원소로 하는 자료형
# - 문법 : 별도의 인덱스 없이 키로 값을 찾음 
# - 문법 : {키1:값1, 키2:값2, ...}
# ------------------------------------------------------------------
# Dict 연산자 & 내장함수
# ------------------------------------------------------------------
# => 사람에 대한 정보 저장 : 이름, 성별, 지역, 전공, 키, 몸무게
personDict = {'name':'홍길동', 'gender':'남', 'local': '대구', 'major':'경영', 'h':178, 'w':70}

# ------------------------------------------------------------------
# => Dict 연산자 => 지원하지 않음 (+, *)
# ------------------------------------------------------------------
# result = personDict + personDict -> x
# result = personDict * 2 -> X
# seq 타입에서 가능한 연산자
# 맵핑 타입에서 불가

# => 멤버연산자(컨데이터 타입)에서만 가능
# => 키만 검사 가능
print(f' Key in dict  => {"name" in personDict }')
print(f' Key in dict  => {"phone" in personDict }')

print(f' value in dict  => {"홍길동" in personDict }')
print(f' value not in dict  => {"대구" not in personDict }')

# ------------------------------------------------------------------
# => Dict 연산자 => 내장함수들 Key 값만 확인
# ------------------------------------------------------------------
# => 최대/최소값 : max()/min()
print(personDict.keys(),personDict.values(), sep ='\n')
print(f'최대값 : {max(personDict)}, 최소값 : {min(personDict)}')

# => 정렬함수 sorted() => key 값만 정렬
print(f"Sorted Dict : {sorted(personDict)}")
```

</details>

<details>
<summary>ex_DictSet.py 원문 펼치기</summary>

```python
# 1. 영어 단어를 입력받아 뜻을 출력
# 없으면 '등록되지 않은 단어입니다' 출력
# -----------------------------------------------------------------------------------
words = {"apple": "사과", "book": "책", "cat": "고양이"}
word = input("영어 단어: ")

# get으로 뜻 조회
meaning = words.get(word, "등록되지 않은 단어입니다")

print(f'{meaning}')
print('______________________________________________________________________________')

# 2. '이름 점수'를 두 번 입력받아 저장하고 평균 출력
# -----------------------------------------------------------------------------------
scores = {}

# 첫 번째 입력 → 이름과 점수 분리 → 딕셔너리에 저장
name, score = input("이름 점수: ").split()
scores[name] = int(score)
# 두 번째 입력 → 이름과 점수 분리 → 딕셔너리에 저장
name, score = input("이름 점수: ").split()
scores[name] = int(score)
average = sum(scores.values())/len(scores)

print(f'scores = {scores}')
print(f'평균 = {average}')
print('______________________________________________________________________________')

# 3. '상품명 수량'을 입력받아 기존 재고에 더하거나 새 상품 추가
# -----------------------------------------------------------------------------------
stock = {"사과": 5, "바나나": 3}

# 상품명과 수량 입력·분리
fruit, count = input("상품명 수량: ").split()


# 수량을 정수로 변환하고 재고 반영
stock[fruit] = stock.get(fruit, 0) + int(count)

print(f'stock = {stock}')
print('______________________________________________________________________________')

# 4. 각 글자의 등장 횟수를 딕셔너리로 만들기 banana
# -----------------------------------------------------------------------------------
word = "banana"
counts = {
    "b": word.count("b"),
    "a": word.count("a"),
    "n": word.count("n"),
}

# 글자를 하나씩 꺼내 counts에 누적


print(f'글자 빈도 = {counts}')
print('______________________________________________________________________________')

# 5. 기준 점수 이상인 과목 이름을 리스트로 출력
# -----------------------------------------------------------------------------------
score = {"국어": 90, "영어": 85, "수학": 100}
standard = int(input("기준 점수: "))
score_key = list(score.keys())

result = [score_key[0]] * (score[score_key[0]] >= standard) + [score_key[1]] * (score[score_key[1]] >= standard) + [score_key[2]] * (score[score_key[2]] >= standard)


print(f'기준 {standard} 이상 과목 = {result}')
print('______________________________________________________________________________')

# 6. 중복을 제거한 단어 개수와 정렬된 목록 출력
# -----------------------------------------------------------------------------------
words = input("단어들: ").split()

unique_words = set(words)

print(f'개수 = {len(unique_words)}')
print(f'정렬된 단어 = {sorted(unique_words)}')
print('______________________________________________________________________________')

# 7. 공통·전체·A만의 취미를 정렬해서 출력
# -----------------------------------------------------------------------------------
hobby_a = set(input("A의 취미: ").split())
hobby_b = set(input("B의 취미: ").split())

print(f'공통 = {sorted(hobby_a & hobby_b)}')
print(f'전체 = {sorted(hobby_a | hobby_b)}')
print(f'A만 = {sorted(hobby_a - hobby_b)}')
print('______________________________________________________________________________')

# 8. 출석자를 입력받아 결석자를 정렬된 리스트로 출력
# -----------------------------------------------------------------------------------
members = {"Tom", "Jane", "Lee", "Kim"}

attended = set(input("단어들: ").split())
absent = members - attended

print(f'출석 = {sorted(absent)}')
print('______________________________________________________________________________')
```

</details>

<details>
<summary>ex_if_01.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 제어문 - 조건식
# - 특정 조건을 만족하는 코드 실행
# - 단순 조건문, 다중 조건문, 중첩 조건문  
# ------------------------------------------------------------------
# 단순 조건문 : 조건식 1개
# ------------------------------------------------------------------
## => 조건이 참일때만 처리
# ------------------------------------------------------------------
# 입력값 조사 후 형변환

# 조건에 따른 코드 실행
num = input("num: ")
if num.isdecimal():
    # only True
    num = int(num)
    print(f'num => {num}')
else:
    # only False
    print(f'num => {num} 0~9로 구성된 숫자만 입력 가능')

# 조건식과 상관 없는 코드
print("Good Luck!")
# ------------------------------------------------------------------
# 다중 조건문 : 조건식 여러개
# ------------------------------------------------------------------
# - 형식 if 조건식1:
#       실행 코드
#       elif 조건식2:
#       실행 코드
#           :
#       else:
#           여러개 조건을 모두 만족하지 못한 경우 실행코드
# ------------------------------------------------------------------
## 입력 받은 데이터가 숫자 또는 알파벳 또는 기타 여부를 출력
## => input() --- 반환 str
## => isalpha(), isdecimal()
in_data = input("메시지 입력: ")

if in_data.isdecimal():
    print(f'{in_data} : 숫자 데이터')

elif in_data.isalpha():
    print(f'{in_data} : 알파벳')

else:
    print(f'{in_data} : 기타')

# ------------------------------------------------------------------
# 중첩 조건문 : 조건문 안에 조건문
# ------------------------------------------------------------------
```

</details>

<details>
<summary>ex_if_02.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 중첩 조건문 : 조건문 안에 조건문
# - 단순 조건문, 다중 조건문, 중첩 조건문  
# ------------------------------------------------------------------
# 덧셈만 가능한 계산기
num1 = input("num1 : ")
num2 = input("num2 : ")
# num1, num2 입력 값 여부 검사

if len(num1) > 0 and len(num2) > 0 :
    print("ok")

    if num1.isdecimal() and num2.isdecimal():
        num1 = int(num1)
        num2 = int(num2)
        print(f'{num1} + {num2} = {num1 + num2}')            
    else:
        print("숫자만 입력 가능합니다")
else:
    print("입력값 누락")
```

</details>

<details>
<summary>ex_if_03.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 조건부 표현식 : 코드라인 줄임
# - 문법 : 참일때 실행 코드 if 조건식 else 거짓일때 실행코드
# ------------------------------------------------------------------
# 입력받은 숫자 홀수 / 짝수 판별
num = input("num: ")
print(f'{num} is odd') if int(num)%2 else print(f'{num} is even') 

result = 'odd' if int(num)%2 else 'even'
print(f'{num} is {result}') 
# num = input("num: ")
# if num%2:
#     print(f'{num} is odd')
# else:
#     print(f'{num} is even')
```

</details>

<details>
<summary>ex_if_04.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 조건부 표현식 : 코드라인 줄임
# - 문법 : 참일때 실행 코드 if 조건식 else 거짓일때 실행코드
# ------------------------------------------------------------------
# 양수/음수/0

num = input("num: ")
print(f'{num} is P') if int(num) > 0 else print(f'{num} is N') if int(num) < 0 else print(f'{num} is Z')

result = 'P' if int(num) > 0 else 'N' if int(num) < 0 else 'Z'
#            -- (1) --                          
#     T                      F
#                                       -- (2) --
#                                 T                       F     
print(f'{num} is {result}')
```

</details>

<details>
<summary>ex_if_Problem.py 원문 펼치기</summary>

```python
# 1. 짝수·홀수 판별 [27페이지]
# 정수를 입력받아 '짝수' 또는 '홀수' 출력
# 힌트: 2로 나눈 나머지 확인
# -----------------------------------------------------------------------------------
num = int(input("정수: "))

print(f'{num} is 홀수') if num % 2 else print(f'{num} is 짝수') 

print('______________________________________________________________________________')


# 2. 합격 판정 [27페이지]
# 60점 이상: 합격 / 미만: 불합격
# 0~100 범위를 벗어나면: 잘못된 점수
# 힌트: 점수 범위가 올바른지 먼저 검사
# -----------------------------------------------------------------------------------
score = int(input("점수: "))

print(f'잘못된 점수') if ((score < 0) or (score > 100)) else print('{score} : 합격') if score >= 60 else print('{score} : 불합격')

print('______________________________________________________________________________')


# 3. 학점 계산 [28페이지]
# 90 이상 A / 80 이상 B / 70 이상 C / 60 이상 D / 나머지 F
# 출력 예: 83점 : B
# 힌트: 높은 점수부터 if → elif → else로 검사
# -----------------------------------------------------------------------------------
score = int(input("점수: "))

# 조건에 따라 grade에 학점 저장
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'

print(f'{score}점 : {grade}')
print('______________________________________________________________________________')


# 4. 세 수 중 가장 큰 수 [28페이지]
# 공백으로 구분된 정수 3개 입력
# max() 없이 if문으로 가장 큰 수 출력
# 힌트: 첫 번째 값을 최댓값으로 두고 나머지 값과 차례로 비교
# -----------------------------------------------------------------------------------
a, b, c = map(int, input("정수 3개: ").split())

largest = a

if b > largest:
    largest = b

if c > largest:
    largest = c

print(f'가장 큰 수: {largest}')
print('______________________________________________________________________________')


# 5. 윤년 판별 [29페이지]
# 4의 배수이면서 100의 배수가 아니거나, 400의 배수이면 윤년
# 출력 예: 2024년은 윤년
# 힌트: 나머지 연산 %, and, or를 조합하고 괄호로 묶기
# -----------------------------------------------------------------------------------
year = int(input("연도: "))

if ((year%4==0) and (year%100!=0)) or (year%400==0):
    result = "윤년"
else:
    result = "평년"
print(f'{year} in {result}')
print('______________________________________________________________________________')


# 6. 로그인 검사 [29페이지]
# 아이디와 비밀번호를 한 줄씩 입력
# '로그인 성공', '비밀번호 오류', '없는 아이디' 중 하나 출력
# 힌트: 아이디 존재 여부를 먼저 확인하고 비밀번호 비교
# -----------------------------------------------------------------------------------
users = {"tom": "1234", "jane": "abcd"}

user_id = input("아이디: ")
password = input("비밀번호: ")

if user_id in users:
    if users[user_id] == password:
        print("로그인 성공")
    else :   
        print("비밀번호 오류")
else :
    print("없는 아이디")    


print('______________________________________________________________________________')


# 7. 입장 요금 [30페이지]
# 8세 미만 또는 65세 이상: 무료
# 8~19세: 1000원 / 20~64세: 2000원
# 힌트: 무료 조건부터 확인
# -----------------------------------------------------------------------------------
age = int(input("나이: "))

if age < 8 or age >= 65:
    print("무료")
elif age <= 19:
    print("요금: 1000원")
else:
    print("요금: 2000원")

print('______________________________________________________________________________')


# 8. 간단 계산기 [30페이지]
# '숫자 연산자 숫자' 형식으로 입력
# 지원 연산자: +, -, *, /
# 0으로 나누면 '0으로 나눌 수 없습니다' 출력
# 힌트: 연산자로 분기하고, 나눗셈에서는 두 번째 숫자 확인
# -----------------------------------------------------------------------------------
first, operator, second = input("계산식: ").split()

first = float(first)
second = float(second)

if operator == '+':
    print(f'{first} + {second} = {first + second}')
elif operator == '-':
    print(f'{first} - {second} = {first - second}')
elif operator == '*':
    print(f'{first} * {second} = {first * second}')
elif operator == '/':
    if second == 0:
        print('0으로 나눌 수 없습니다')
    else:
        print(f'{first} / {second} = {first / second}')
else:
    print('0으로 나눌 수 없습니다')
print('______________________________________________________________________________')
```

</details>

<details>
<summary>ex_range.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 순서있는 자료형 - (4) range
# - 특징 : 연속 되거나 일정한 규칙이 있는 정수를 범위로 표현하는 타입
# - 문법 : range(시작숫자, 끝숫자 + 1, 간격)
# ------------------------------------------------------------------
# 1 ~ 50 까지 정수를 data라는 변수에 저장
# data = [1,2,3,....,50] -> x
numObj = range(1, 51)

print(f'numObj type : {type(numObj)}, data : {numObj}')
print(f'numObj range => list type : {type(list(numObj))}, data : {list(numObj)}')

# 2의 배수만 저장
twoObj = range(2, 51, 2)

print(f'twoObj type : {type(twoObj)}, data : {twoObj}')
print(f'twoObj range => tuple type : {type(tuple(twoObj))}, data : {tuple(twoObj)}')
```

</details>

<details>
<summary>ex_set_01.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 집합 자료형 - Set
# - 특징 : 중복 데이터 저장하지 않음
#       : index, Key 없음, 순서도 없음
# - 문법 : 변수명 = {1, True, "Good"}
#         변수명 = {}    <- 빈 dict
#               = set() <- 빈 set     
# ------------------------------------------------------------------
# set 인스턴스 생성
data = set()
print(f'data type: {type(data)}, 원소 개수: {len(data)}개, 데이터 : {data}')

# 중복 값이 있으면 자체적으로 중복 제거함
data = {1, 4, 1, 5, "Good", 2, False, 1}
print(f'data type: {type(data)}, 원소 개수: {len(data)}개, 데이터 : {data}')

# 중복값, 변경 가능 원소 허용 안함
# set 안에 값은 변경 할 수 없는 값만 가능함 list x -> tuple o
# data = {1, 4, 1, 5, [11, 44]} ->  unhashable type: 'list'
data = {1, 4, 1.0, 5, (11, 44)}
print(f'data type: {type(data)}, 원소 개수: {len(data)}개, 데이터 : {data}')
```

</details>

<details>
<summary>ex_set_02.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 집합 자료형 - Set
# - 특징 : 중복 데이터 저장하지 않음
#       : index, Key 없음, 순서도 없음
# - 문법 : 변수명 = {1, True, "Good"}
#         변수명 = {}    <- 빈 dict
#               = set() <- 빈 set     
# ------------------------------------------------------------------
# set 관련 연산자 & 내장함수
# ------------------------------------------------------------------
data = {1, 4, 1, 5, 2, 1, -5, 11}
print(f'data type: {type(data)}, 원소 개수: {len(data)}개, 데이터 : {data}')
# ------------------------------------------------------------------
# set 관련 연산자
# ------------------------------------------------------------------
# print(f'덧셈 : {data + data}')  # 미지원 기능
# print(f'곱셈 : {data * 2}')  # 미지원 기능

# => 멤버 연산자 : in / not in
print(f'멤버 연산자 in     => { 1 in data }')
print(f'멤버 연산자 not in => { 1 not in data }')
# ------------------------------------------------------------------
# set 관련 내장함수
# ------------------------------------------------------------------
print(f'최대값 : {max(data)}, 최소값 : {min(data)}, 합계 : {sum(data)}')
print(f'오름차순 : {sorted(data)}, 내림차순 : {sorted(data, reverse=True)}')
```

</details>

<details>
<summary>ex_set_03.py 원문 펼치기</summary>

```python
# ------------------------------------------------------------------
# 집합 자료형 - Set
# - 특징 : 중복 데이터 저장하지 않음
#       : index, Key 없음, 순서도 없음
# - 문법 : 변수명 = {1, True, "Good"}
#         변수명 = {}    <- 빈 dict
#               = set() <- 빈 set     
# ------------------------------------------------------------------
# set 전용 메서드
# ------------------------------------------------------------------

## => 원소 추가 메서드 : add(데이터)
sdata = set()

sdata.add(10)
sdata.add(7)
sdata.add(7)
sdata.add(2)
sdata.add(7)
print(f'sdata : {sdata}')

## => 한번에 여러가 추가 : update(데이터)
sdata.update([11,7,9,11,7,7])
print(f'sdata : {sdata}')

## => 원소 삭제 : remove(data)
sdata.remove(11)
print(f'sdata : {sdata}')
# sdata.remove(5) -> Error
# sdata.discard(5) -> ok

# pop -> 앞에 순서대로 
print(sdata.pop()) # 2
print(sdata.pop()) # 7
print(sdata.pop()) # 9
```

</details>

<!-- DAY_REVIEW_END -->

---

<!-- EXERCISE_REVIEW_START -->

## 과제·연습문제로 복습하기

2026-11-30 보완: 다시 올린 과제와 학생용 연습 파일을 이번 정리에 포함했습니다. 문제 원본과 작성 코드는 유지하고, 이 절에 해설과 예시를 덧붙입니다.

### 컨테이너·조건문 연습 1단계 (work2.py)

[실제 작성한 Python 파일 열기](../WORK/work2.py) · 48문제

검증: 문제에 제시된 예제 **91개**와 파일 전체 순차 실행을 확인했습니다. 반복문·컴프리헨션을 쓰지 않는 조건도 확인했습니다.

| 구분 | 번호 | 문제 |
|---|---|---|
| List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) | 1 | 꺼내기와 자르기 |
| List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) | 2 | 추가와 삭제 |
| List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) | 3 | 값 바꾸기와 확인 |
| List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) | 4 | 정렬과 통계 |
| List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) | 5 | 합치기와 반복 |
| Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) | 1 | 꺼내기와 자료형 확인 |
| Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) | 2 | 언패킹 |
| Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) | 3 | 새 튜플 만들기 |
| Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) | 4 | 개수 세기와 위치 찾기 |
| Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) | 1 | 꺼내기와 자르기 |
| Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) | 2 | 대문자 · 소문자 · 길이 |
| Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) | 3 | 찾기와 바꾸기 |
| Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) | 4 | 나누기와 붙이기 |
| Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) | 5 | 문장 만들기 |
| Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) | 1 | 값 꺼내기 |
| Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) | 2 | 추가와 수정 |
| Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) | 3 | 없는 키 조회하기 |
| Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) | 4 | 삭제하기 |
| Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) | 5 | 값으로 통계 내기 |
| Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) | 1 | 중복 제거 |
| Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) | 2 | 추가와 삭제 |
| Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) | 3 | 집합 연산 |
| Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) | 4 | 포함 여부 확인 |
| range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) | 1 | range 를 리스트로 바꾸기 |
| range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) | 2 | 1 부터 n 까지 |
| range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) | 3 | range 에서 꺼내기 |
| range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) | 4 | 짝수 목록과 홀수 목록 |
| 단순 조건  (if · if ~ else) | 1 | 성인 확인 |
| 단순 조건  (if · if ~ else) | 2 | 짝수와 홀수 |
| 단순 조건  (if · if ~ else) | 3 | 음수만 바꾸기 |
| 단순 조건  (if · if ~ else) | 4 | 장바구니에 있는지 |
| 다중 조건  (if ~ elif ~ else) | 1 | 양수 · 음수 · 0 |
| 다중 조건  (if ~ elif ~ else) | 2 | 학점 |
| 다중 조건  (if ~ elif ~ else) | 3 | 계절 |
| 다중 조건  (if ~ elif ~ else) | 4 | 가위바위보 |
| 중첩 조건  (if 안의 if) | 1 | 양수일 때만 짝홀 판별 |
| 중첩 조건  (if 안의 if) | 2 | 로그인 |
| 중첩 조건  (if 안의 if) | 3 | 놀이기구 탑승 |
| 중첩 조건  (if 안의 if) | 4 | 재고 확인 후 주문 |
| 조건부 표현식  (값1 if 조건 else 값2) | 1 | 짝수와 홀수를 한 줄로 |
| 조건부 표현식  (값1 if 조건 else 값2) | 2 | 더 큰 수 |
| 조건부 표현식  (값1 if 조건 else 값2) | 3 | 합격 여부 |
| 조건부 표현식  (값1 if 조건 else 값2) | 4 | 배송비 |
| 종합  (컨테이너 자료형 + 조건문) | 1 | 평균으로 통과 판정 |
| 종합  (컨테이너 자료형 + 조건문) | 2 | 아이디 검사 |
| 종합  (컨테이너 자료형 + 조건문) | 3 | 단어 퀴즈 |
| 종합  (컨테이너 자료형 + 조건문) | 4 | 출석 확인 |
| 종합  (컨테이너 자료형 + 조건문) | 5 | 숫자 살펴보기 |

문제별 제목을 눌러 풀이 흐름과 소스코드, 실행 예시를 펼쳐 보세요. 입력 안내 문구는 생략하고 출력값만 표시했습니다.

<details>
<summary>List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) · (1) 꺼내기와 자르기</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**현재 작성 코드**

```python
fruits = ["사과", "바나나", "포도", "딸기", "키위"]
print(f'{fruits[0]}')
print(f'{fruits[-1]}')
print(f'{len(fruits)}')
print(f'{fruits[1:4]}')
```

**실행 결과**

```text
사과
키위
5
['바나나', '포도', '딸기']
```

</details>

<details>
<summary>List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) · (2) 추가와 삭제</summary>

**풀이 흐름**

`append()`은 리스트 끝에 원소 하나를 추가합니다. `insert()`은 지정 인덱스에 원소를 끼워 넣습니다. `remove()`은 지정한 값을 삭제합니다. 리스트에서는 처음 발견한 하나만 삭제합니다.

**입력 예시**

```text
40
```

**현재 작성 코드**

```python
nums = [10, 20, 30]
num = int(input('num: '))
nums.append(num)
nums.insert(0, 0)
nums.remove(20)
print(f'{nums}')
```

**실행 결과**

```text
[0, 10, 30, 40]
```

</details>

<details>
<summary>List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) · (3) 값 바꾸기와 확인</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
1 노랑
```

**현재 작성 코드**

```python
colors = ["빨강", "파랑", "초록"]
position, color = input("위치 색: ").split()
position = int(position)

colors[position] = color

print(f'{colors}')
print(f'{'초록'in colors}')
```

**실행 결과**

```text
['빨강', '노랑', '초록']
True
```

</details>

<details>
<summary>List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) · (4) 정렬과 통계</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다. `max()`은 비교 대상 중 가장 큰 값을 구합니다.

**입력 예시**

```text
5 2 9
```

**현재 작성 코드**

```python
nums = list(map(int, input("정수 세 개: ").split()))
print(f'{sorted(nums)}')
print(f'{sorted(nums,reverse = True)}')
print(f'합계: {sum(nums)}')
print(f'최대: {max(nums)}')
print(f'최소: {min(nums)}')
```

**실행 결과**

```text
[2, 5, 9]
[9, 5, 2]
합계: 16
최대: 9
최소: 2
```

</details>

<details>
<summary>List  (만들기 · 인덱싱 · 슬라이싱 · 추가 · 삭제 · 정렬) · (5) 합치기와 반복</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
가 나
다
```

**현재 작성 코드**

```python
a = input("첫 번째 줄: ").split()
b = input("두 번째 줄: ").split()
print(f'{a + b}')
print(f'{a * 2}')
print(f'{len(a * 2)}')
```

**실행 결과**

```text
['가', '나', '다']
['가', '나', '가', '나']
4
```

</details>

<details>
<summary>Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) · (1) 꺼내기와 자료형 확인</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다.

**현재 작성 코드**

```python
point = (3, 7, 5)
print(f'{point[0]}')
print(f'{point[2]}')
print(f'{len(point)}')
print(f'{type(point)}')
```

**실행 결과**

```text
3
5
3
<class 'tuple'>
```

</details>

<details>
<summary>Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) · (2) 언패킹</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
홍길동 20 대구
```

**현재 작성 코드**

```python
info = tuple(input("이름 나이 도시: ").split())
print(f'{info}')
name, age, city = info
print(f'{name} / {city} / {age}')
```

**실행 결과**

```text
('홍길동', '20', '대구')
홍길동 / 대구 / 20
```

</details>

<details>
<summary>Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) · (3) 새 튜플 만들기</summary>

**풀이 흐름**

입력값의 자료형을 확인한 뒤 연산 결과를 변수에 저장하고, 지정된 형식으로 출력합니다.

**입력 예시**

```text
4
```

**현재 작성 코드**

```python
t = (1, 2, 3)
num = int(input('num: '))
t2 = t + (num,)
print(f'{t}')
print(f'{t2}')
```

**실행 결과**

```text
(1, 2, 3)
(1, 2, 3, 4)
```

</details>

<details>
<summary>Tuple  (만들기 · 인덱싱 · 언패킹 · 바꿀 수 없는 자료형) · (4) 개수 세기와 위치 찾기</summary>

**풀이 흐름**

`count()`은 지정한 값이나 문자열의 등장 횟수를 셉니다. `index()`은 값이 처음 나오는 위치를 찾습니다. 없으면 ValueError입니다.

**입력 예시**

```text
90
```

**현재 작성 코드**

```python
scores = (90, 80, 90, 70, 90)
num = int(input("score: "))
print(f'{scores.count(num)} 번') 
print(f'위치: {scores.index(num)}')
```

**실행 결과**

```text
3 번
위치: 0
```

</details>

<details>
<summary>Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) · (1) 꺼내기와 자르기</summary>

**풀이 흐름**

 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
python
```

**현재 작성 코드**

```python
word = input("word: ")
print(f'{word[0]}')
print(f'{word[-1]}')
print(f'{word[:3]}')
print(f'{word[::-1]}')
```

**실행 결과**

```text
p
n
pyt
nohtyp
```

</details>

<details>
<summary>Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) · (2) 대문자 · 소문자 · 길이</summary>

**풀이 흐름**

`upper()`은 대문자로 바꾼 새 문자열을 만듭니다. `lower()`은 소문자로 바꾼 새 문자열을 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
Hello Python
```

**현재 작성 코드**

```python
word = input("word: ")
print(f'{word.upper()}')
print(f'{word.lower()}')
print(f'{len(word)}')
```

**실행 결과**

```text
HELLO PYTHON
hello python
12
```

</details>

<details>
<summary>Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) · (3) 찾기와 바꾸기</summary>

**풀이 흐름**

`count()`은 지정한 값이나 문자열의 등장 횟수를 셉니다. `index()`은 값이 처음 나오는 위치를 찾습니다. 없으면 ValueError입니다. `replace()`은 대상 문자열을 바꾼 새 문자열을 만듭니다.

**입력 예시**

```text
나는 사과와 사과 주스를 좋아해
사과
포도
```

**현재 작성 코드**

```python
sentence = input("문장: ")
find_word = input("찾을 단어: ")
replace_word = input("바꿀 단어: ")

print(f'{sentence.count(find_word)} 번')
print(f'위치: {sentence.index(find_word)}')
print(f'{sentence.replace(find_word, replace_word)}')
```

**실행 결과**

```text
2 번
위치: 3
나는 포도와 포도 주스를 좋아해
```

</details>

<details>
<summary>Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) · (4) 나누기와 붙이기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `join()`은 구분자로 문자열 원소들을 연결합니다.

**입력 예시**

```text
2026-11-25
```

**현재 작성 코드**

```python
today = input("날짜  2026-11-25 입력: ").split('-')
print(f'{today}')
print(f'{"/".join(today)}')
```

**실행 결과**

```text
['2026', '11', '25']
2026/11/25
```

</details>

<details>
<summary>Str  (인덱싱 · 슬라이싱 · 메서드 · f-string) · (5) 문장 만들기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
홍길동 20
```

**현재 작성 코드**

```python
sentence = input("이름 나이").split()
print(f'이름: {sentence[0]}, 나이: {sentence[1]}세')
print(f'내년에는 {int(sentence[1]) + 1}세')
```

**실행 결과**

```text
이름: 홍길동, 나이: 20세
내년에는 21세
```

</details>

<details>
<summary>Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) · (1) 값 꺼내기</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다. `keys()`은 딕셔너리의 키들을 확인합니다. `values()`은 딕셔너리 값들을 대상으로 합계·평균 등을 계산합니다.

**현재 작성 코드**

```python
student = {"name": "홍길동", "age": 20, "city": "대구"}
print(f'{student["name"]}')
print(f'{len(student)}')
print(f'{list(student.keys())}')
print(f'{list(student.values())}')
```

**실행 결과**

```text
홍길동
3
['name', 'age', 'city']
['홍길동', 20, '대구']
```

</details>

<details>
<summary>Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) · (2) 추가와 수정</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `update()`은 여러 원소를 추가하거나 기존 값을 갱신합니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
수학 100
```

**현재 작성 코드**

```python
score = {"국어": 90, "영어": 85}
key, value = input("과목 점수: ").split()
score.update({key: int(value)})
print(f'{score}')
print(f'{len(score)} 과목')
```

**실행 결과**

```text
{'국어': 90, '영어': 85, '수학': 100}
3 과목
```

</details>

<details>
<summary>Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) · (3) 없는 키 조회하기</summary>

**풀이 흐름**

`get()`은 키로 값을 조회하고, 없는 키에는 지정한 기본값을 사용합니다.

**입력 예시**

```text
라면
```

**현재 작성 코드**

```python
price = {"김밥": 3000, "라면": 4000, "우동": 5000}
menu = input("menu: ")
print(f'{menu in price}')
print(f'가격: {price.get(menu, 0)}')
```

**실행 결과**

```text
True
가격: 4000
```

</details>

<details>
<summary>Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) · (4) 삭제하기</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
라면
```

**현재 작성 코드**

```python
stock = {"김밥": 10, "라면": 5, "우동": 8}
menu = input("menu: ")
print(f'삭제된 수량: {stock[menu]}')
del(stock[menu])
print(f'{stock}')
print(f'{len(stock)} 개')
```

**실행 결과**

```text
삭제된 수량: 5
{'김밥': 10, '우동': 8}
2 개
```

</details>

<details>
<summary>Dict  (키와 값 · 추가 · 수정 · 삭제 · 조회) · (5) 값으로 통계 내기</summary>

**풀이 흐름**

`sum()`은 숫자 원소의 합계를 계산합니다. `max()`은 비교 대상 중 가장 큰 값을 구합니다. `values()`은 딕셔너리 값들을 대상으로 합계·평균 등을 계산합니다. `len()`은 문자 또는 원소의 개수를 셉니다. `items()`은 키와 값의 쌍을 확인합니다.

**현재 작성 코드**

```python
score = {"국어": 90, "영어": 85, "수학": 100}
print(f'합계: {sum(score.values())}')
print(f'평균: {sum(score.values())/len(score):.1f}')
print(f'최고: {max(score.values())}')
print(f'{list(score.items())}')
```

**실행 결과**

```text
합계: 275
평균: 91.7
최고: 100
[('국어', 90), ('영어', 85), ('수학', 100)]
```

</details>

<details>
<summary>Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) · (1) 중복 제거</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다.

**입력 예시**

```text
사과 포도 사과 귤 포도
```

**현재 작성 코드**

```python
words = input("word: ").split()
words = set(words)
print(f'{len(words)} 개')
print(f'{sorted(words)}')
```

**실행 결과**

```text
3 개
['귤', '사과', '포도']
```

</details>

<details>
<summary>Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) · (2) 추가와 삭제</summary>

**풀이 흐름**

`add()`은 집합에 한 원소를 추가합니다. `remove()`은 지정한 값을 삭제합니다. 리스트에서는 처음 발견한 하나만 삭제합니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
5
```

**현재 작성 코드**

```python
s = {1, 2, 3}
num = int(input("num: "))
s.add(num)
s.remove(2)
print(f'{sorted(s)}')
print(f'{len(s)} 개')
```

**실행 결과**

```text
[1, 3, 5]
3 개
```

</details>

<details>
<summary>Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) · (3) 집합 연산</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다.

**입력 예시**

```text
사과 포도 딸기
포도 키위
```

**현재 작성 코드**

```python
a = input("fruit: ").split()
a = set(a)
b = input("fruit: ").split()
b = set(b)
print(f'교집합: {sorted(a & b)}')
print(f'합집합: {sorted(a | b)}')
print(f'차집합: {sorted(a - b)}')
```

**실행 결과**

```text
교집합: ['포도']
합집합: ['딸기', '사과', '키위', '포도']
차집합: ['딸기', '사과']
```

</details>

<details>
<summary>Set  (중복 없는 자료형 · 추가 · 삭제 · 집합 연산) · (4) 포함 여부 확인</summary>

**풀이 흐름**

`lower()`은 소문자로 바꾼 새 문자열을 만듭니다.

**입력 예시**

```text
PNG
```

**현재 작성 코드**

```python
allowed = {"jpg", "png", "gif"}
file = input("file: ")

print(f'{file.lower()}')
print(f'{file.lower() in allowed}')
```

**실행 결과**

```text
png
True
```

</details>

<details>
<summary>range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) · (1) range 를 리스트로 바꾸기</summary>

**풀이 흐름**

`range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다.

**현재 작성 코드**

```python
print(f'{list(range(5))}')
print(f'{list(range(1,6))}')
print(f'{list(range(0,9,2))}')
print(f'{list(range(5,0,-1))}')
```

**실행 결과**

```text
[0, 1, 2, 3, 4]
[1, 2, 3, 4, 5]
[0, 2, 4, 6, 8]
[5, 4, 3, 2, 1]
```

</details>

<details>
<summary>range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) · (2) 1 부터 n 까지</summary>

**풀이 흐름**

`range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. `sum()`은 숫자 원소의 합계를 계산합니다.

**입력 예시**

```text
5
```

**현재 작성 코드**

```python
num = int(input("num: "))
num_list = list(range(1,num + 1))
print(f'{num_list}')
print(f'개수: {len(num_list)}')
print(f'합계: {sum(num_list)}')
```

**실행 결과**

```text
[1, 2, 3, 4, 5]
개수: 5
합계: 15
```

</details>

<details>
<summary>range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) · (3) range 에서 꺼내기</summary>

**풀이 흐름**

`range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
50
```

**현재 작성 코드**

```python
r = range(10, 101, 10)
print(f'{r[0]}')
print(f'{r[-1]}')
print(f'{len(r)}')
print(f'{list(r[2:5])}')

num = int(input("num: "))
print(f'{num in r}')
```

**실행 결과**

```text
10
100
10
[30, 40, 50]
True
```

</details>

<details>
<summary>range()  (시작 · 끝 · 간격 · 리스트로 바꾸기) · (4) 짝수 목록과 홀수 목록</summary>

**풀이 흐름**

`range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
7
```

**현재 작성 코드**

```python
n = int(input("2 이상 n: "))
even = list(range(2, n + 1, 2))
odd  = list(range(1, n + 1, 2))
print(f'{even}')
print(f'{odd}')
print(f'짝수 {len(even)} 개, 홀수 {len(odd)} 개')
```

**실행 결과**

```text
[2, 4, 6]
[1, 3, 5, 7]
짝수 3 개, 홀수 4 개
```

</details>

<details>
<summary>단순 조건  (if · if ~ else) · (1) 성인 확인</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
20
```

**현재 작성 코드**

```python
age = int(input("age: "))
if age >= 19: print("성인")
else        : print("미성년자")
```

**실행 결과**

```text
성인
```

</details>

<details>
<summary>단순 조건  (if · if ~ else) · (2) 짝수와 홀수</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
8
```

**현재 작성 코드**

```python
num = int(input("num: "))
if num%2    : print("홀수")
else        : print("짝수")
```

**실행 결과**

```text
짝수
```

</details>

<details>
<summary>단순 조건  (if · if ~ else) · (3) 음수만 바꾸기</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
-7
```

**현재 작성 코드**

```python
num = int(input("num: "))
if num < 0  : print(f"{num * -1}")
else        : print(f"{num}")
```

**실행 결과**

```text
7
```

</details>

<details>
<summary>단순 조건  (if · if ~ else) · (4) 장바구니에 있는지</summary>

**풀이 흐름**

`index()`은 값이 처음 나오는 위치를 찾습니다. 없으면 ValueError입니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
우유
```

**현재 작성 코드**

```python
cart = ["사과", "우유", "빵"]
product = input("product: ")

if product in cart: print(f"{product}: {cart.index(product) + 1}번째")
else              : print(f"{product}: 없음")
```

**실행 결과**

```text
우유: 2번째
```

</details>

<details>
<summary>다중 조건  (if ~ elif ~ else) · (1) 양수 · 음수 · 0</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
5
```

**현재 작성 코드**

```python
num = int(input("num: "))
if num > 0   :
    print("양수")
elif num < 0 :
    print("음수")
else         :
    print("0")
```

**실행 결과**

```text
양수
```

</details>

<details>
<summary>다중 조건  (if ~ elif ~ else) · (2) 학점</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
85
```

**현재 작성 코드**

```python
score = int(input("score: "))
if score >= 90   :
    print(f"{score}점: A")
elif score >= 80 :
    print(f"{score}점: B")
elif score >= 70 :
    print(f"{score}점: c")    
else         :
    print(f"{score}점: F")
```

**실행 결과**

```text
85점: B
```

</details>

<details>
<summary>다중 조건  (if ~ elif ~ else) · (3) 계절</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
4
```

**현재 작성 코드**

```python
month = int(input("month: "))

if not 1 <= month <= 12:
    season = '잘못된 월'
elif month <= 2 or month == 12:
    season = '겨울'
elif month <= 5:
    season = '봄'
elif month <= 8:
    season = '여름'
else:
    season = '가을'

print(f'{season}')
```

**실행 결과**

```text
봄
```

</details>

<details>
<summary>다중 조건  (if ~ elif ~ else) · (4) 가위바위보</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
가위 보
```

**현재 작성 코드**

```python
A, B = input("가위바위보: ").split()
if A == B:
    print('비김')
elif (A, B) in (('가위', '보'), ('바위', '가위'), ('보', '바위')):
    print('A 승')
else:
    print('B 승')
```

**실행 결과**

```text
A 승
```

</details>

<details>
<summary>중첩 조건  (if 안의 if) · (1) 양수일 때만 짝홀 판별</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
6
```

**현재 작성 코드**

```python
num = int(input("num: "))
if num > 0:
    if num%2:
        print("홀수")
    else:    
        print("짝수")
else:
    print("양수가 아닙니다")
```

**실행 결과**

```text
짝수
```

</details>

<details>
<summary>중첩 조건  (if 안의 if) · (2) 로그인</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
python
1234
```

**현재 작성 코드**

```python
saved_id = "python"
saved_pw = "1234"

user_id = input("아이디: ")
password = input("비밀번호: ")
if user_id==saved_id:

    if password==saved_pw:
        print("로그인 성공")
    else:
        print("비밀번호 오류")
else:
    print("없는 아이디")
```

**실행 결과**

```text
로그인 성공
```

</details>

<details>
<summary>중첩 조건  (if 안의 if) · (3) 놀이기구 탑승</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
130 8
```

**현재 작성 코드**

```python
h, age = map(int, input("h age: ").split())
if h >= 120:
    if age >= 10:
        print("탑승 가능")
    else :
        print("보호자 동반")
else:
    print("탑승 불가")
```

**실행 결과**

```text
보호자 동반
```

</details>

<details>
<summary>중첩 조건  (if 안의 if) · (4) 재고 확인 후 주문</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
라면 3
```

**현재 작성 코드**

```python
stock = {"김밥": 10, "라면": 5, "우동": 8}
product, quantity = input("상품 수량: ").split()
quantity = int(quantity)
if product in stock:
    if stock[product] >= quantity:
        stock[product] -= quantity
        print(f"주문 완료 (남은 재고 {stock[product]})")
    else :
        print("재고 부족")
else:
    print("없는 상품")
```

**실행 결과**

```text
주문 완료 (남은 재고 2)
```

</details>

<details>
<summary>조건부 표현식  (값1 if 조건 else 값2) · (1) 짝수와 홀수를 한 줄로</summary>

**풀이 흐름**

입력값의 자료형을 확인한 뒤 연산 결과를 변수에 저장하고, 지정된 형식으로 출력합니다.

**입력 예시**

```text
8
```

**현재 작성 코드**

```python
num = int(input("num: "))
result = '홀수' if num%2 else '짝수'
print(f'{num} 은(는) {result}')
```

**실행 결과**

```text
8 은(는) 짝수
```

</details>

<details>
<summary>조건부 표현식  (값1 if 조건 else 값2) · (2) 더 큰 수</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
3 9
```

**현재 작성 코드**

```python
num1, num2 = map(int, input("num1, num2: ").split())
big = num1 if num1> num2 else num2
print(f'큰 수: {big}')
```

**실행 결과**

```text
큰 수: 9
```

</details>

<details>
<summary>조건부 표현식  (값1 if 조건 else 값2) · (3) 합격 여부</summary>

**풀이 흐름**

입력값의 자료형을 확인한 뒤 연산 결과를 변수에 저장하고, 지정된 형식으로 출력합니다.

**입력 예시**

```text
75
```

**현재 작성 코드**

```python
score = int(input("score: "))
result = '합격' if score >= 60 else '불합격'
print(f'{score}점: {result}')
```

**실행 결과**

```text
75점: 합격
```

</details>

<details>
<summary>조건부 표현식  (값1 if 조건 else 값2) · (4) 배송비</summary>

**풀이 흐름**

입력값의 자료형을 확인한 뒤 연산 결과를 변수에 저장하고, 지정된 형식으로 출력합니다.

**입력 예시**

```text
25000
```

**현재 작성 코드**

```python
cost = int(input("cost: "))
delivery = 0 if cost >= 30000 else 3000
total = cost + delivery
print(f'배송비: {delivery}')
print(f'결제 금액: {total}')
```

**실행 결과**

```text
배송비: 3000
결제 금액: 28000
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (1) 평균으로 통과 판정</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `sum()`은 숫자 원소의 합계를 계산합니다. `len()`은 문자 또는 원소의 개수를 셉니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
70 80 45
```

**현재 작성 코드**

```python
score = list(map(int, input("점수 세 개: ").split()))
avg = sum(score)/len(score)
print(f'평균: {avg:.1f}')
result = '통과' if avg >= 60 else '재시험'
print(f'{result}')
```

**실행 결과**

```text
평균: 65.0
통과
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (2) 아이디 검사</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다. `isascii()`은 ASCII 범위의 문자로만 구성되었는지 검사합니다. `isalnum()`은 문자·숫자로만 구성되었는지 검사합니다. 영문만으로 제한되지는 않습니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
python3
```

**현재 작성 코드**

```python
user_id  = input("ID: ")
if  not 4<=len(user_id)<=10:
    print('길이 오류')
elif not (user_id.isascii() and user_id.isalnum()):
    print(f'문자 오류')
else:
    print(f'사용 가능')
```

**실행 결과**

```text
사용 가능
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (3) 단어 퀴즈</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
book
책
```

**현재 작성 코드**

```python
words = {"apple": "사과", "book": "책", "cat": "고양이"}
word    = input("영어 단어: ")
meaning = input("뜻: ")

if word in words:
    if words[word] == meaning:
        print('정답')
    else:
        print(f'오답 (정답: {words[word]})')
else:
    print('없는 단어')
```

**실행 결과**

```text
정답
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (4) 출석 확인</summary>

**풀이 흐름**

`set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
Tom Lee
```

**현재 작성 코드**

```python
members = {"Tom", "Jane", "Lee", "Kim"}
attended = set(input("출석자: ").split())
absent = members - attended
print(f'{sorted(absent)}')

if not absent:
    print(f'전원 출석')
else:
    print(f'결석 {len(absent)}명')
```

**실행 결과**

```text
['Jane', 'Kim']
결석 2명
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (5) 숫자 살펴보기</summary>

**풀이 흐름**

`range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
10
```

**현재 작성 코드**

```python
n = int(input("1 이상 n: "))
n_list = list(range(3,n + 1,3))
print(n_list)

if n >= 100 :
    print('세 자리 이상')
elif n >= 10:
    print('두 자리')
else:
    print('한 자리')
```

**실행 결과**

```text
[3, 6, 9]
두 자리
```

</details>

### 컨테이너·조건문 연습 2단계 (work3.py)

[실제 작성한 Python 파일 열기](../WORK/work3.py) · 38문제

검증: 문제에 제시된 예제 **76개**와 파일 전체 순차 실행을 확인했습니다. 반복문·컴프리헨션을 쓰지 않는 조건도 확인했습니다.

| 구분 | 번호 | 문제 |
|---|---|---|
| List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) | 1 | 가운데 값 |
| List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) | 2 | 처음과 끝 바꾸기 |
| List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) | 3 | 좌석표 |
| List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) | 4 | 점수와 등수 |
| Tuple  (값 교환 · 언패킹 · 튜플이 든 리스트) | 1 | 교환과 정렬 |
| Tuple  (값 교환 · 언패킹 · 튜플이 든 리스트) | 2 | 학생 명단 |
| Tuple  (값 교환 · 언패킹 · 튜플이 든 리스트) | 3 | 초를 시 · 분 · 초로 |
| Str  (슬라이싱 · 메서드 조합 · f-string) | 1 | 이메일 아이디 가리기 |
| Str  (슬라이싱 · 메서드 조합 · f-string) | 2 | 거꾸로 읽어도 같은 문장 |
| Str  (슬라이싱 · 메서드 조합 · f-string) | 3 | 전화번호 정리 |
| Str  (슬라이싱 · 메서드 조합 · f-string) | 4 | 이니셜 만들기 |
| Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) | 1 | 딕셔너리 안의 딕셔너리 |
| Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) | 2 | 원본은 그대로 |
| Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) | 3 | 개수 세기 |
| Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) | 4 | 값으로 키 찾기 |
| Set  (집합 연산 · 부분집합 · 중복 확인) | 1 | 공통 글자 |
| Set  (집합 연산 · 부분집합 · 중복 확인) | 2 | 필수 과목 확인 |
| Set  (집합 연산 · 부분집합 · 중복 확인) | 3 | 중복 확인 |
| range()  (간격 · 거꾸로 세기 · 슬라이싱) | 1 | 배수 목록 |
| range()  (간격 · 거꾸로 세기 · 슬라이싱) | 2 | 올라갔다 내려오기 |
| range()  (간격 · 거꾸로 세기 · 슬라이싱) | 3 | range 자르기 |
| 단순 조건  (if · if ~ else · and / or / not · in) | 1 | 큰 수를 앞으로 |
| 단순 조건  (if · if ~ else · and / or / not · in) | 2 | 아이디 등록 |
| 단순 조건  (if · if ~ else · and / or / not · in) | 3 | 비밀번호 조건 |
| 다중 조건  (if ~ elif ~ else · 조건의 순서) | 1 | 주차 요금 |
| 다중 조건  (if ~ elif ~ else · 조건의 순서) | 2 | 세 수의 순서 |
| 다중 조건  (if ~ elif ~ else · 조건의 순서) | 3 | 글자의 종류 |
| 중첩 조건  (if 안의 if · 조건을 단계별로 나누기) | 1 | 회원 할인 |
| 중첩 조건  (if 안의 if · 조건을 단계별로 나누기) | 2 | 삼각형 판별 |
| 중첩 조건  (if 안의 if · 조건을 단계별로 나누기) | 3 | 출금하기 |
| 조건부 표현식  (값1 if 조건 else 값2 · 이어 쓰기) | 1 | 두 수의 차이 |
| 조건부 표현식  (값1 if 조건 else 값2 · 이어 쓰기) | 2 | 다음 수 |
| 조건부 표현식  (값1 if 조건 else 값2 · 이어 쓰기) | 3 | 상 · 중 · 하 |
| 종합  (컨테이너 자료형 + 조건문) | 1 | 과목 점수 평가 |
| 종합  (컨테이너 자료형 + 조건문) | 2 | 번호 맞히기 |
| 종합  (컨테이너 자료형 + 조건문) | 3 | 자판기 |
| 종합  (컨테이너 자료형 + 조건문) | 4 | 날짜 검사 |
| 종합  (컨테이너 자료형 + 조건문) | 5 | 문장 살펴보기 |

문제별 제목을 눌러 풀이 흐름과 소스코드, 실행 예시를 펼쳐 보세요. 입력 안내 문구는 생략하고 출력값만 표시했습니다.

<details>
<summary>List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) · (1) 가운데 값</summary>

**풀이 흐름**

`sort()`은 원본 리스트를 정렬합니다. 반환값은 None입니다. `map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `pop()`은 지정 위치나 키의 원소를 삭제하고 꺼낸 값을 돌려줍니다.

**입력 예시**

```text
5 1 9 3 7
```

**현재 작성 코드**

```python
nums = list(map(int, input("정수 다섯 개: ").split()))
nums.sort()
print(f'{nums}')
print(f'가운데: {nums.pop(2)}')
print(f'{nums}')
```

**실행 결과**

```text
[1, 3, 5, 7, 9]
가운데: 5
[1, 3, 7, 9]
```

</details>

<details>
<summary>List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) · (2) 처음과 끝 바꾸기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
가 나 다 라 마
```

**현재 작성 코드**

```python
words = input("(2개 이상) Words: ").split()
words[0], words[-1] = words[-1], words[0]
print(f'{words}')
print(f'{words[::2]}')
```

**실행 결과**

```text
['마', '나', '다', '라', '가']
['마', '다', '가']
```

</details>

<details>
<summary>List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) · (3) 좌석표</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다.

**입력 예시**

```text
1 2
```

**현재 작성 코드**

```python
seats = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

row, col = map(int, input("Row column: ").split())

print(f'{seats[row][col]}')
print(f'{seats[row]}')
print(f'합계: {sum(seats[row])}')
print(f'{seats[-1][-1]}')
```

**실행 결과**

```text
6
[4, 5, 6]
합계: 15
9
```

</details>

<details>
<summary>List  (정렬 · 슬라이싱 · 값 교환 · 2차원 리스트) · (4) 점수와 등수</summary>

**풀이 흐름**

`index()`은 값이 처음 나오는 위치를 찾습니다. 없으면 ValueError입니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다.

**입력 예시**

```text
Lee
```

**현재 작성 코드**

```python
names = ["Tom", "Jane", "Lee", "Kim"]
scores = [70, 95, 85, 60]

name = input("Name: ")

point = scores[names.index(name)]
rank = sorted(scores, reverse=True).index(point) + 1
print(f'{name}: {point}점')
print(f'{rank}등')
```

**실행 결과**

```text
Lee: 85점
2등
```

</details>

<details>
<summary>Tuple  (값 교환 · 언패킹 · 튜플이 든 리스트) · (1) 교환과 정렬</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
3 7
```

**현재 작성 코드**

```python
pair = tuple(map(int, input("Two integers: ").split()))

print(f'{pair[::-1]}')
print(f'{tuple(sorted(pair))}')
```

**실행 결과**

```text
(7, 3)
(3, 7)
```

</details>

<details>
<summary>Tuple  (값 교환 · 언패킹 · 튜플이 든 리스트) · (2) 학생 명단</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
2
```

**현재 작성 코드**

```python
students = [("Tom", 90), ("Jane", 85), ("Lee", 100)]

number = int(input("Student number: "))

name, point = students[number - 1]
print(f'{name}: {point}점')
print(f'{len(students)} 명')
print(f'{students[-1][0]}')
```

**실행 결과**

```text
Jane: 85점
3 명
Lee
```

</details>

<details>
<summary>Tuple  (값 교환 · 언패킹 · 튜플이 든 리스트) · (3) 초를 시 · 분 · 초로</summary>

**풀이 흐름**

`divmod()`은 몫과 나머지를 한 쌍으로 구합니다.

**입력 예시**

```text
3725
```

**현재 작성 코드**

```python
seconds = int(input("Seconds: "))

print(f'{divmod(seconds, 60)}')
hour, rest = divmod(seconds, 3600)
minute, second = divmod(rest, 60)
print(f'{(hour, minute, second)}')
```

**실행 결과**

```text
(62, 5)
(1, 2, 5)
```

</details>

<details>
<summary>Str  (슬라이싱 · 메서드 조합 · f-string) · (1) 이메일 아이디 가리기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
python@gmail.com
```

**현재 작성 코드**

```python
email = input("Email: ")

user_id, domain = email.split('@')
print(f'{user_id[:2]}{"*" * (len(user_id) - 2)}@{domain}')
```

**실행 결과**

```text
py****@gmail.com
```

</details>

<details>
<summary>Str  (슬라이싱 · 메서드 조합 · f-string) · (2) 거꾸로 읽어도 같은 문장</summary>

**풀이 흐름**

`replace()`은 대상 문자열을 바꾼 새 문자열을 만듭니다. `lower()`은 소문자로 바꾼 새 문자열을 만듭니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
Never odd or even
```

**현재 작성 코드**

```python
sentence = input("Sentence: ")

cleaned = sentence.lower().replace(' ', '')
print(f'{cleaned}')
print(f'{cleaned == cleaned[::-1]}')
```

**실행 결과**

```text
neveroddoreven
True
```

</details>

<details>
<summary>Str  (슬라이싱 · 메서드 조합 · f-string) · (3) 전화번호 정리</summary>

**풀이 흐름**

`replace()`은 대상 문자열을 바꾼 새 문자열을 만듭니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
010 1234 5678
```

**현재 작성 코드**

```python
phone = input("Phone: ")

digits = phone.replace(' ', '').replace('.', '')
print(f'{digits}')
print(f'{digits[:3]}-{digits[3:7]}-{digits[7:]}')
```

**실행 결과**

```text
01012345678
010-1234-5678
```

</details>

<details>
<summary>Str  (슬라이싱 · 메서드 조합 · f-string) · (4) 이니셜 만들기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `upper()`은 대문자로 바꾼 새 문자열을 만듭니다.

**입력 예시**

```text
hong gil dong
```

**현재 작성 코드**

```python
first, middle, last = input("Three name words: ").split()

print(f'{first[0].upper()}.{middle[0].upper()}.{last[0].upper()}')
print(f'{first.capitalize()} {middle.capitalize()} {last.capitalize()}')
```

**실행 결과**

```text
H.G.D
Hong Gil Dong
```

</details>

<details>
<summary>Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) · (1) 딕셔너리 안의 딕셔너리</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
jane
```

**현재 작성 코드**

```python
users = {"tom": {"age": 20, "city": "서울"},
         "jane": {"age": 31, "city": "대구"}}

user_id = input("User ID: ")

print(f'{users[user_id]["age"]} {users[user_id]["city"]}')
users[user_id]['age'] += 1
print(f'{users[user_id]}')
print(f'{len(users)} 명')
```

**실행 결과**

```text
31 대구
{'age': 32, 'city': '대구'}
2 명
```

</details>

<details>
<summary>Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) · (2) 원본은 그대로</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `copy()`은 바깥 컨테이너의 얕은 복사본을 만듭니다.

**입력 예시**

```text
크기 L
```

**현재 작성 코드**

```python
base = {"색": "검정", "크기": "M"}

key, value = input("Item value: ").split()

option = base.copy()
option[key] = value
print(f'{base}')
print(f'{option}')
```

**실행 결과**

```text
{'색': '검정', '크기': 'M'}
{'색': '검정', '크기': 'L'}
```

</details>

<details>
<summary>Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) · (3) 개수 세기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `get()`은 키로 값을 조회하고, 없는 키에는 지정한 기본값을 사용합니다. `len()`은 문자 또는 원소의 개수를 셉니다. `sum()`은 숫자 원소의 합계를 계산합니다. `values()`은 딕셔너리 값들을 대상으로 합계·평균 등을 계산합니다.

**입력 예시**

```text
사과 키위
```

**현재 작성 코드**

```python
count = {"사과": 2, "포도": 1}

fruit1, fruit2 = input("Two fruits: ").split()

count[fruit1] = count.get(fruit1, 0) + 1
count[fruit2] = count.get(fruit2, 0) + 1
print(f'{count}')
print(f'{len(count)} 종류')
print(f'{sum(count.values())} 개')
```

**실행 결과**

```text
{'사과': 3, '포도': 1, '키위': 1}
3 종류
5 개
```

</details>

<details>
<summary>Dict  (중첩 · 복사 · 기본값 · 키와 값 찾기) · (4) 값으로 키 찾기</summary>

**풀이 흐름**

`keys()`은 딕셔너리의 키들을 확인합니다. `values()`은 딕셔너리 값들을 대상으로 합계·평균 등을 계산합니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `index()`은 값이 처음 나오는 위치를 찾습니다. 없으면 ValueError입니다.

**입력 예시**

```text
053
```

**현재 작성 코드**

```python
code = {"서울": "02", "부산": "051", "대구": "053"}

number = input("Area code: ")

keys = list(code.keys())
values = list(code.values())
print(f'{keys[values.index(number)]}')
print(f'{sorted(code)}')
```

**실행 결과**

```text
대구
['대구', '부산', '서울']
```

</details>

<details>
<summary>Set  (집합 연산 · 부분집합 · 중복 확인) · (1) 공통 글자</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
apple grape
```

**현재 작성 코드**

```python
word1, word2 = input("Two words: ").split()

a, b = set(word1), set(word2)
print(f'{sorted(a & b)}')
print(f'{sorted(a - b)}')
print(f'{len(a | b)}')
```

**실행 결과**

```text
['a', 'e', 'p']
['l']
6
```

</details>

<details>
<summary>Set  (집합 연산 · 부분집합 · 중복 확인) · (2) 필수 과목 확인</summary>

**풀이 흐름**

`set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다.

**입력 예시**

```text
영어 미술 국어
```

**현재 작성 코드**

```python
required = {"국어", "영어", "수학"}

taken = set(input("Courses: ").split())

print(f'{sorted(required - taken)}')
print(f'{required <= taken}')
```

**실행 결과**

```text
['수학']
False
```

</details>

<details>
<summary>Set  (집합 연산 · 부분집합 · 중복 확인) · (3) 중복 확인</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
귤 사과 귤 배 포도
```

**현재 작성 코드**

```python
words = input("Words: ").split()

unique = set(words)
print(f'{len(words) != len(unique)}')
print(f'{sorted(unique, reverse=True)[:3]}')
```

**실행 결과**

```text
True
['포도', '사과', '배']
```

</details>

<details>
<summary>range()  (간격 · 거꾸로 세기 · 슬라이싱) · (1) 배수 목록</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. `sum()`은 숫자 원소의 합계를 계산합니다.

**입력 예시**

```text
20 6
```

**현재 작성 코드**

```python
n, k = map(int, input("n k: ").split())

numbers = list(range(k, n + 1, k))
print(f'{numbers}')
print(f'개수: {len(numbers)}')
print(f'합계: {sum(numbers)}')
```

**실행 결과**

```text
[6, 12, 18]
개수: 3
합계: 36
```

</details>

<details>
<summary>range()  (간격 · 거꾸로 세기 · 슬라이싱) · (2) 올라갔다 내려오기</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다.

**입력 예시**

```text
3 7
```

**현재 작성 코드**

```python
a, b = map(int, input("a b: ").split())

print(f'{list(range(a, b + 1))}')
print(f'{list(range(b, a - 1, -1))}')
```

**실행 결과**

```text
[3, 4, 5, 6, 7]
[7, 6, 5, 4, 3]
```

</details>

<details>
<summary>range()  (간격 · 거꾸로 세기 · 슬라이싱) · (3) range 자르기</summary>

**풀이 흐름**

`range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
10
```

**현재 작성 코드**

```python
n = int(input("n: "))

r = range(1, n + 1)
print(f'{list(r[:3])}')
print(f'{list(r[-3:])}')
print(f'합계: {sum(r[1::2])}')
```

**실행 결과**

```text
[1, 2, 3]
[8, 9, 10]
합계: 30
```

</details>

<details>
<summary>단순 조건  (if · if ~ else · and / or / not · in) · (1) 큰 수를 앞으로</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
3 8
```

**현재 작성 코드**

```python
a, b = map(int, input("a b: ").split())

if a < b:
    a, b = b, a
print(f'{a} {b}')
print(f'차이: {a - b}')
```

**실행 결과**

```text
8 3
차이: 5
```

</details>

<details>
<summary>단순 조건  (if · if ~ else · and / or / not · in) · (2) 아이디 등록</summary>

**풀이 흐름**

`append()`은 리스트 끝에 원소 하나를 추가합니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
lee
```

**현재 작성 코드**

```python
members = ["tom", "jane"]

user_id = input("User ID: ")

if user_id in members:
    print(f'이미 있는 아이디')
else:
    members.append(user_id)
    print(f'등록 완료')
print(f'{members}')
```

**실행 결과**

```text
등록 완료
['tom', 'jane', 'lee']
```

</details>

<details>
<summary>단순 조건  (if · if ~ else · and / or / not · in) · (3) 비밀번호 조건</summary>

**풀이 흐름**

`len()`은 문자 또는 원소의 개수를 셉니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
python2026
```

**현재 작성 코드**

```python
password = input("Password: ")

if len(password) >= 8 and not password.isdigit():
    print(f'사용 가능')
else:
    print(f'사용 불가')
```

**실행 결과**

```text
사용 가능
```

</details>

<details>
<summary>다중 조건  (if ~ elif ~ else · 조건의 순서) · (1) 주차 요금</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
45
```

**현재 작성 코드**

```python
minutes = int(input("Parking minutes: "))

if minutes <= 30:
    fee = 0
elif minutes <= 60:
    fee = 1000
elif minutes <= 120:
    fee = 2000
else:
    fee = 5000
print(f'{minutes}분: {fee}원')
```

**실행 결과**

```text
45분: 1000원
```

</details>

<details>
<summary>다중 조건  (if ~ elif ~ else · 조건의 순서) · (2) 세 수의 순서</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
1 5 9
```

**현재 작성 코드**

```python
a, b, c = map(int, input("Three integers: ").split())

if a == b == c:
    result = '모두 같음'
elif a < b < c:
    result = '오름차순'
elif a > b > c:
    result = '내림차순'
else:
    result = '섞여 있음'
print(f'{result}')
```

**실행 결과**

```text
오름차순
```

</details>

<details>
<summary>다중 조건  (if ~ elif ~ else · 조건의 순서) · (3) 글자의 종류</summary>

**풀이 흐름**

`isdecimal()`은 십진 숫자 문자로만 구성되었는지 검사합니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
7
```

**현재 작성 코드**

```python
character = input("Character: ")

if character.isdecimal():
    result = '숫자'
elif 'A' <= character <= 'Z':
    result = '대문자'
elif 'a' <= character <= 'z':
    result = '소문자'
else:
    result = '기타'
print(f'{result}')
```

**실행 결과**

```text
숫자
```

</details>

<details>
<summary>중첩 조건  (if 안의 if · 조건을 단계별로 나누기) · (1) 회원 할인</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
60000 y
```

**현재 작성 코드**

```python
amount, member = input("Amount member(y/n): ").split()
amount = int(amount)

if member == 'y':
    rate = 20 if amount >= 50000 else 10
else:
    rate = 5 if amount >= 50000 else 0
payment = amount - amount * rate // 100
print(f'할인율: {rate}%')
print(f'결제 금액: {payment}')
```

**실행 결과**

```text
할인율: 20%
결제 금액: 48000
```

</details>

<details>
<summary>중첩 조건  (if 안의 if · 조건을 단계별로 나누기) · (2) 삼각형 판별</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
3 3 5
```

**현재 작성 코드**

```python
a, b, c = map(int, input("Three sides: ").split())

short, middle, longest = sorted((a, b, c))
if short <= 0 or short + middle <= longest:
    print(f'삼각형 아님')
else:
    if a == b == c:
        print(f'정삼각형')
    elif a == b or b == c or a == c:
        print(f'이등변삼각형')
    else:
        print(f'일반 삼각형')
```

**실행 결과**

```text
이등변삼각형
```

</details>

<details>
<summary>중첩 조건  (if 안의 if · 조건을 단계별로 나누기) · (3) 출금하기</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
20000
```

**현재 작성 코드**

```python
balance = 50000

amount = int(input("Withdrawal amount: "))

if amount <= 0:
    print(f'잘못된 금액')
elif amount % 1000 != 0:
    print(f'1000원 단위로 입력')
elif amount > balance:
    print(f'잔액 부족')
else:
    balance -= amount
    print(f'출금 완료 (잔액 {balance}원)')
```

**실행 결과**

```text
출금 완료 (잔액 30000원)
```

</details>

<details>
<summary>조건부 표현식  (값1 if 조건 else 값2 · 이어 쓰기) · (1) 두 수의 차이</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
3 10
```

**현재 작성 코드**

```python
a, b = map(int, input("Two integers: ").split())

diff = a - b if a >= b else b - a
print(f'차이: {diff}')
```

**실행 결과**

```text
차이: 7
```

</details>

<details>
<summary>조건부 표현식  (값1 if 조건 else 값2 · 이어 쓰기) · (2) 다음 수</summary>

**풀이 흐름**

입력값의 자료형을 확인한 뒤 연산 결과를 변수에 저장하고, 지정된 형식으로 출력합니다.

**입력 예시**

```text
12
```

**현재 작성 코드**

```python
n = int(input("Positive integer: "))

result = n // 2 if n % 2 == 0 else n * 3 + 1
print(f'{n} → {result}')
```

**실행 결과**

```text
12 → 6
```

</details>

<details>
<summary>조건부 표현식  (값1 if 조건 else 값2 · 이어 쓰기) · (3) 상 · 중 · 하</summary>

**풀이 흐름**

입력값의 자료형을 확인한 뒤 연산 결과를 변수에 저장하고, 지정된 형식으로 출력합니다.

**입력 예시**

```text
65
```

**현재 작성 코드**

```python
score = int(input("Score: "))

grade = '상' if score >= 80 else '중' if score >= 50 else '하'
print(f'{score}점: {grade}')
```

**실행 결과**

```text
65점: 중
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (1) 과목 점수 평가</summary>

**풀이 흐름**

`sum()`은 숫자 원소의 합계를 계산합니다. `len()`은 문자 또는 원소의 개수를 셉니다. `values()`은 딕셔너리 값들을 대상으로 합계·평균 등을 계산합니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
영어
```

**현재 작성 코드**

```python
score = {"국어": 90, "영어": 70, "수학": 95}

subject = input("Subject: ")

if subject not in score:
    print(f'없는 과목')
else:
    average = sum(score.values()) / len(score)
    print(f'{subject}: {score[subject]}점')
    print('평균 이상' if score[subject] >= average else '평균 미만')
```

**실행 결과**

```text
영어: 70점
평균 미만
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (2) 번호 맞히기</summary>

**풀이 흐름**

`set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `len()`은 문자 또는 원소의 개수를 셉니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
3 11 7 31
```

**현재 작성 코드**

```python
lucky = {3, 11, 25, 31}

numbers = set(map(int, input("Four different integers: ").split()))

matched = numbers & lucky
print(f'{sorted(matched)}')
if len(matched) == 4:
    print(f'1등')
elif len(matched) == 3:
    print(f'2등')
elif len(matched) == 2:
    print(f'3등')
else:
    print(f'낙첨')
```

**실행 결과**

```text
[3, 11, 31]
2등
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (3) 자판기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `divmod()`은 몫과 나머지를 한 쌍으로 구합니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
물 2000
```

**현재 작성 코드**

```python
price = {"콜라": 1200, "물": 800, "주스": 1500}

menu, money = input("Menu money: ").split()
money = int(money)

if menu not in price:
    print(f'없는 메뉴')
elif money < price[menu]:
    print(f'{price[menu] - money}원 부족')
else:
    change = money - price[menu]
    coin500, rest = divmod(change, 500)
    coin100 = rest // 100
    print(f'거스름돈: {change}원')
    print(f'500원 {coin500}개, 100원 {coin100}개')
```

**실행 결과**

```text
거스름돈: 1200원
500원 2개, 100원 2개
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (4) 날짜 검사</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
2 30
```

**현재 작성 코드**

```python
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

month, day = map(int, input("Month day: ").split())

if not 1 <= month <= 12:
    print(f'잘못된 월')
elif not 1 <= day <= days[month - 1]:
    print(f'잘못된 일')
else:
    print(f'올바른 날짜')
```

**실행 결과**

```text
잘못된 일
```

</details>

<details>
<summary>종합  (컨테이너 자료형 + 조건문) · (5) 문장 살펴보기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
나는 오늘 나는 간다
```

**현재 작성 코드**

```python
sentence = input("Sentence: ")

words = sentence.split()
unique = set(words)
print(f'단어: {len(words)}')
print(f'서로 다른 단어: {len(unique)}')
print('중복 있음' if len(words) != len(unique) else '중복 없음')
```

**실행 결과**

```text
단어: 4
서로 다른 단어: 3
중복 있음
```

</details>

### 컨테이너·조건문 연습 3단계 (work4.py)

[실제 작성한 Python 파일 열기](../WORK/work4.py) · 23문제

검증: 문제에 제시된 예제 **46개**와 파일 전체 순차 실행을 확인했습니다. 반복문·컴프리헨션을 쓰지 않는 조건도 확인했습니다.

| 구분 | 번호 | 문제 |
|---|---|---|
| List · Tuple  (회전 · 순위 · 좌표 계산) | 1 | 리스트 회전 |
| List · Tuple  (회전 · 순위 · 좌표 계산) | 2 | 두 번째로 큰 값 |
| List · Tuple  (회전 · 순위 · 좌표 계산) | 3 | 두 점 사이 |
| Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) | 1 | 카드 번호 가리기 |
| Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) | 2 | 단어 순서 뒤집기 |
| Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) | 3 | 파일 경로 나누기 |
| Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) | 4 | 몇 분 뒤의 시각 |
| Dict · Set  (두 딕셔너리 비교 · 합치기 · 집계) | 1 | 두 가게 메뉴 비교 |
| Dict · Set  (두 딕셔너리 비교 · 합치기 · 집계) | 2 | 두 창고의 재고 |
| Dict · Set  (두 딕셔너리 비교 · 합치기 · 집계) | 3 | 투표 집계 |
| range()  (수열 만들기 · 구간 계산) | 1 | 일정하게 변하는 수열 |
| range()  (수열 만들기 · 구간 계산) | 2 | 게시판 페이지 |
| 조건문  (다중 조건 · 중첩 조건 · 조건 엮기) | 1 | 그 달은 며칠까지 |
| 조건문  (다중 조건 · 중첩 조건 · 조건 엮기) | 2 | 학점에 + 붙이기 |
| 조건문  (다중 조건 · 중첩 조건 · 조건 엮기) | 3 | 택배 요금 |
| 조건문  (다중 조건 · 중첩 조건 · 조건 엮기) | 4 | 숫자 야구 |
| 조건부 표현식  (문자열 만들기 · 이어 쓰기) | 1 | 시간 표시 |
| 조건부 표현식  (문자열 만들기 · 이어 쓰기) | 2 | 두 수 비교하기 |
| 작은 프로그램  (컨테이너 자료형 + 조건문 종합) | 1 | 계산서 |
| 작은 프로그램  (컨테이너 자료형 + 조건문 종합) | 2 | 도서 대출과 반납 |
| 작은 프로그램  (컨테이너 자료형 + 조건문 종합) | 3 | 비밀번호 강도 |
| 작은 프로그램  (컨테이너 자료형 + 조건문 종합) | 4 | 가위바위보 세 판 |
| 작은 프로그램  (컨테이너 자료형 + 조건문 종합) | 5 | 좌석 예매 |

문제별 제목을 눌러 풀이 흐름과 소스코드, 실행 예시를 펼쳐 보세요. 입력 안내 문구는 생략하고 출력값만 표시했습니다.

<details>
<summary>List · Tuple  (회전 · 순위 · 좌표 계산) · (1) 리스트 회전</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
가 나 다 라 마
2
```

**현재 작성 코드**

```python
words = input("Words: ").split()
k = int(input("Rotation count: "))

if words:
    shift = k % len(words)
    rotated = words[-shift:] + words[:-shift]
else:
    rotated = []
print(f'{rotated}')
print(f'{rotated == words}')
```

**실행 결과**

```text
['라', '마', '가', '나', '다']
False
```

</details>

<details>
<summary>List · Tuple  (회전 · 순위 · 좌표 계산) · (2) 두 번째로 큰 값</summary>

**풀이 흐름**

`append()`은 리스트 끝에 원소 하나를 추가합니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `index()`은 값이 처음 나오는 위치를 찾습니다. 없으면 ValueError입니다. `count()`은 지정한 값이나 문자열의 등장 횟수를 셉니다.

**입력 예시**

```text
7
```

**현재 작성 코드**

```python
nums = [5, 9, 3, 9, 5, 1]

num = int(input("Integer: "))

nums.append(num)
second = sorted(set(nums), reverse=True)[1]
print(f'두 번째로 큰 값: {second}')
print(f'위치: {nums.index(second)}')
print(f'횟수: {nums.count(second)}')
```

**실행 결과**

```text
두 번째로 큰 값: 7
위치: 6
횟수: 1
```

</details>

<details>
<summary>List · Tuple  (회전 · 순위 · 좌표 계산) · (3) 두 점 사이</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다.

**입력 예시**

```text
1 2
5 10
```

**현재 작성 코드**

```python
p1 = tuple(map(int, input("Point 1 (x y): ").split()))
p2 = tuple(map(int, input("Point 2 (x y): ").split()))

x1, y1 = p1
x2, y2 = p2
midpoint = ((x1 + x2) / 2, (y1 + y2) / 2)
distances = (abs(x1 - x2), abs(y1 - y2))
print(f'{midpoint}')
print(f'{distances}')
print(f'거리 합: {sum(distances)}')
```

**실행 결과**

```text
(3.0, 6.0)
(4, 8)
거리 합: 12
```

</details>

<details>
<summary>Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) · (1) 카드 번호 가리기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `len()`은 문자 또는 원소의 개수를 셉니다. `replace()`은 대상 문자열을 바꾼 새 문자열을 만듭니다.

**입력 예시**

```text
1234-5678-9012-3456
```

**현재 작성 코드**

```python
card = input("Card number: ")

first, middle1, middle2, last = card.split('-')
print(f'{first}-{"*" * len(middle1)}-{"*" * len(middle2)}-{last}')
print(f'{len(card.replace("-", ""))} 자리')
```

**실행 결과**

```text
1234-****-****-3456
16 자리
```

</details>

<details>
<summary>Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) · (2) 단어 순서 뒤집기</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `join()`은 구분자로 문자열 원소들을 연결합니다. 슬라이싱은 `[시작:끝:간격]`으로 읽고 끝 위치는 제외합니다.

**입력 예시**

```text
나는 오늘 파이썬을 배운다
```

**현재 작성 코드**

```python
sentence = input("Sentence: ")

words = sentence.split()
print(' '.join(words[::-1]))
words[0], words[-1] = words[-1], words[0]
print(' '.join(words))
```

**실행 결과**

```text
배운다 파이썬을 오늘 나는
배운다 오늘 파이썬을 나는
```

</details>

<details>
<summary>Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) · (3) 파일 경로 나누기</summary>

**풀이 흐름**

`upper()`은 대문자로 바꾼 새 문자열을 만듭니다.

**입력 예시**

```text
data/2026/report.final.xlsx
```

**현재 작성 코드**

```python
path = input("File path: ")

folder, filename = path.rsplit('/', 1)
name, extension = filename.rsplit('.', 1)
print(f'폴더: {folder}')
print(f'이름: {name}')
print(f'확장자: {extension.upper()}')
```

**실행 결과**

```text
폴더: data/2026
이름: report.final
확장자: XLSX
```

</details>

<details>
<summary>Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산) · (4) 몇 분 뒤의 시각</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `divmod()`은 몫과 나머지를 한 쌍으로 구합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
09:45
30
```

**현재 작성 코드**

```python
hour, minute = map(int, input("HH:MM: ").split(":"))
elapsed = int(input("Elapsed minutes: "))

total_minutes = (hour * 60 + minute + elapsed) % (24 * 60)
new_hour, new_minute = divmod(total_minutes, 60)
print(f'{new_hour:02d}:{new_minute:02d}')
```

**실행 결과**

```text
10:15
```

</details>

<details>
<summary>Dict · Set  (두 딕셔너리 비교 · 합치기 · 집계) · (1) 두 가게 메뉴 비교</summary>

**풀이 흐름**

`sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `min()`은 비교 대상 중 가장 작은 값을 구합니다. `keys()`은 딕셔너리의 키들을 확인합니다.

**입력 예시**

```text
라면
```

**현재 작성 코드**

```python
a = {"김밥": 3000, "라면": 4000, "우동": 5500}
b = {"라면": 3500, "우동": 5500, "돈까스": 8000}

menu = input("Menu: ")

print(f'{sorted(a.keys() & b.keys())}')
print(f'{sorted(a.keys() - b.keys())}')
print(f'싼 가격: {min(a[menu], b[menu])}')
print(f'차이: {abs(a[menu] - b[menu])}')
```

**실행 결과**

```text
['라면', '우동']
['김밥']
싼 가격: 3500
차이: 500
```

</details>

<details>
<summary>Dict · Set  (두 딕셔너리 비교 · 합치기 · 집계) · (2) 두 창고의 재고</summary>

**풀이 흐름**

`get()`은 키로 값을 조회하고, 없는 키에는 지정한 기본값을 사용합니다. `sorted()`은 원본을 유지하면서 정렬한 새 리스트를 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다. `keys()`은 딕셔너리의 키들을 확인합니다. `values()`은 딕셔너리 값들을 대상으로 합계·평균 등을 계산합니다.

**입력 예시**

```text
라면
```

**현재 작성 코드**

```python
main = {"김밥": 10, "라면": 5}
sub = {"라면": 3, "우동": 8}

product = input("Product: ")

quantity = main.get(product, 0) + sub.get(product, 0)
print(f'{product}: {quantity}개')
print(f'{sorted(main.keys() | sub.keys())}')
print(f'전체: {sum(main.values()) + sum(sub.values())}')
```

**실행 결과**

```text
라면: 8개
['김밥', '라면', '우동']
전체: 26
```

</details>

<details>
<summary>Dict · Set  (두 딕셔너리 비교 · 합치기 · 집계) · (3) 투표 집계</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `max()`은 비교 대상 중 가장 큰 값을 구합니다. `count()`은 지정한 값이나 문자열의 등장 횟수를 셉니다. `values()`은 딕셔너리 값들을 대상으로 합계·평균 등을 계산합니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
가 나 나 다 나 가
```

**현재 작성 코드**

```python
candidates = ("가", "나", "다")

votes = input("Votes: ").split()

first, second, third = candidates
counts = {first: votes.count(first), second: votes.count(second), third: votes.count(third)}
highest = max(counts.values())
if counts[first] == highest:
    winner = first
elif counts[second] == highest:
    winner = second
else:
    winner = third
print(f'{counts}')
print(f'당선: {winner} ({highest}표)')
```

**실행 결과**

```text
{'가': 2, '나': 3, '다': 1}
당선: 나 (3표)
```

</details>

<details>
<summary>range()  (수열 만들기 · 구간 계산) · (1) 일정하게 변하는 수열</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다.

**입력 예시**

```text
3 4 5
```

**현재 작성 코드**

```python
start, step, count = map(int, input("Start step count: ").split())

sequence = list(range(start, start + step * count, step))
print(f'{sequence}')
print(f'마지막: {sequence[-1]}')
print(f'합계: {sum(sequence)}')
```

**실행 결과**

```text
[3, 7, 11, 15, 19]
마지막: 19
합계: 55
```

</details>

<details>
<summary>range()  (수열 만들기 · 구간 계산) · (2) 게시판 페이지</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `min()`은 비교 대상 중 가장 작은 값을 구합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `range()`은 끝값을 제외하는 규칙적인 정수 범위를 만듭니다.

**입력 예시**

```text
23 5 2
```

**현재 작성 코드**

```python
total, page_size, page = map(int, input("Total page_size page: ").split())

pages = (total + page_size - 1) // page_size
first = (page - 1) * page_size + 1
last = min(page * page_size, total)
print(f'전체 페이지: {pages}')
print(f'{list(range(first, last + 1))}')
```

**실행 결과**

```text
전체 페이지: 5
[6, 7, 8, 9, 10]
```

</details>

<details>
<summary>조건문  (다중 조건 · 중첩 조건 · 조건 엮기) · (1) 그 달은 며칠까지</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
2024 2
```

**현재 작성 코드**

```python
year, month = map(int, input("Year month: ").split())

if not 1 <= month <= 12:
    print(f'잘못된 월')
else:
    if month == 2:
        leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
        days = 29 if leap else 28
    elif month in (4, 6, 9, 11):
        days = 30
    else:
        days = 31
    print(f'{days}일')
```

**실행 결과**

```text
29일
```

</details>

<details>
<summary>조건문  (다중 조건 · 중첩 조건 · 조건 엮기) · (2) 학점에 + 붙이기</summary>

**풀이 흐름**

 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
87
```

**현재 작성 코드**

```python
score = int(input("Score: "))

if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'
if grade != 'F' and (score % 10 >= 7 or score == 100):
    grade += '+'
print(f'{grade}')
```

**실행 결과**

```text
B+
```

</details>

<details>
<summary>조건문  (다중 조건 · 중첩 조건 · 조건 엮기) · (3) 택배 요금</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
4 제주
```

**현재 작성 코드**

```python
weight, region = input("Weight region: ").split()
weight = float(weight)

if weight > 10:
    print(f'접수 불가')
else:
    if weight <= 2:
        fee = 3000
    elif weight <= 5:
        fee = 4000
    else:
        fee = 6000
    if region == '제주':
        fee += 3000
    elif region == '도서':
        fee += 5000
    print(f'요금: {fee}원')
```

**실행 결과**

```text
요금: 7000원
```

</details>

<details>
<summary>조건문  (다중 조건 · 중첩 조건 · 조건 엮기) · (4) 숫자 야구</summary>

**풀이 흐름**

`sum()`은 숫자 원소의 합계를 계산합니다. `len()`은 문자 또는 원소의 개수를 셉니다. `set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
472
```

**현재 작성 코드**

```python
answer = "427"

guess = input("Three different digits: ")

strike = sum((guess[0] == answer[0], guess[1] == answer[1], guess[2] == answer[2]))
ball = len(set(guess) & set(answer)) - strike
if strike == 3:
    print(f'정답')
elif strike == 0 and ball == 0:
    print(f'아웃')
else:
    print(f'{strike}S {ball}B')
```

**실행 결과**

```text
1S 2B
```

</details>

<details>
<summary>조건부 표현식  (문자열 만들기 · 이어 쓰기) · (1) 시간 표시</summary>

**풀이 흐름**

입력값의 자료형을 확인한 뒤 연산 결과를 변수에 저장하고, 지정된 형식으로 출력합니다.

**입력 예시**

```text
45
```

**현재 작성 코드**

```python
seconds = int(input("Seconds: "))

message = f'{seconds}초' if seconds < 60 else f'{seconds // 60}분 {seconds % 60}초'
print(f'{message}')
```

**실행 결과**

```text
45초
```

</details>

<details>
<summary>조건부 표현식  (문자열 만들기 · 이어 쓰기) · (2) 두 수 비교하기</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
17 5
```

**현재 작성 코드**

```python
a, b = map(int, input("Two integers: ").split())

symbol = '>' if a > b else '<' if a < b else '='
quotient = a // b if b != 0 else '계산 불가'
print(f'{a} {symbol} {b}')
print(f'몫: {quotient}')
```

**실행 결과**

```text
17 > 5
몫: 3
```

</details>

<details>
<summary>작은 프로그램  (컨테이너 자료형 + 조건문 종합) · (1) 계산서</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다.

**입력 예시**

```text
돈까스 3 우동 2
```

**현재 작성 코드**

```python
price = {"김밥": 3000, "라면": 4000,
         "우동": 5000, "돈까스": 8000}

menu1, quantity1, menu2, quantity2 = input("Menu quantity menu quantity: ").split()
quantity1 = int(quantity1)
quantity2 = int(quantity2)

amount1 = price[menu1] * quantity1
amount2 = price[menu2] * quantity2
total = amount1 + amount2
discount = total // 10 if total >= 30000 else 0
print(f'{menu1}: {amount1}원')
print(f'{menu2}: {amount2}원')
print(f'합계: {total}원')
print(f'할인: {discount}원')
print(f'결제: {total - discount}원')
```

**실행 결과**

```text
돈까스: 24000원
우동: 10000원
합계: 34000원
할인: 3400원
결제: 30600원
```

</details>

<details>
<summary>작은 프로그램  (컨테이너 자료형 + 조건문 종합) · (2) 도서 대출과 반납</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
대출 파이썬
```

**현재 작성 코드**

```python
books = {"파이썬": 2, "자바": 0, "C언어": 1}

action, title = input("Action book: ").split()

if title not in books:
    print(f'없는 책')
elif action == '대출':
    if books[title] > 0:
        books[title] -= 1
        print(f'대출 완료')
    else:
        print(f'대출 불가')
elif action == '반납':
    books[title] += 1
    print(f'반납 완료')
print(f'{books}')
```

**실행 결과**

```text
대출 완료
{'파이썬': 1, '자바': 0, 'C언어': 1}
```

</details>

<details>
<summary>작은 프로그램  (컨테이너 자료형 + 조건문 종합) · (3) 비밀번호 강도</summary>

**풀이 흐름**

`set()`은 중복을 없애고 집합 연산에 사용할 집합을 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다. `len()`은 문자 또는 원소의 개수를 셉니다.

**입력 예시**

```text
Python2026
```

**현재 작성 코드**

```python
password = input("Password: ")

digits = set('0123456789')
uppercase = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
lowercase = set('abcdefghijklmnopqrstuvwxyz')
characters = set(password)
conditions = (len(password) >= 8, bool(characters & digits),
              bool(characters & uppercase), bool(characters & lowercase))
count = sum(conditions)
print(f'만족한 조건: {count}')
print('강함' if count == 4 else '보통' if count == 3 else '약함')
```

**실행 결과**

```text
만족한 조건: 4
강함
```

</details>

<details>
<summary>작은 프로그램  (컨테이너 자료형 + 조건문 종합) · (4) 가위바위보 세 판</summary>

**풀이 흐름**

`split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `sum()`은 숫자 원소의 합계를 계산합니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
가위 바위 보
보 바위 가위
```

**현재 작성 코드**

```python
win = {"가위": "보", "바위": "가위", "보": "바위"}

a_moves = input("A: three moves: ").split()
b_moves = input("B: three moves: ").split()

a_wins = sum((win[a_moves[0]] == b_moves[0], win[a_moves[1]] == b_moves[1], win[a_moves[2]] == b_moves[2]))
b_wins = sum((win[b_moves[0]] == a_moves[0], win[b_moves[1]] == a_moves[1], win[b_moves[2]] == a_moves[2]))
print(f'A {a_wins}승, B {b_wins}승')
if a_wins > b_wins:
    print(f'A 승리')
elif a_wins < b_wins:
    print(f'B 승리')
else:
    print(f'무승부')
```

**실행 결과**

```text
A 1승, B 1승
무승부
```

</details>

<details>
<summary>작은 프로그램  (컨테이너 자료형 + 조건문 종합) · (5) 좌석 예매</summary>

**풀이 흐름**

`map()`은 각 원소에 int 같은 변환 함수를 적용합니다. `split()`은 입력 문자열을 구분자로 나누어 리스트로 만듭니다. `count()`은 지정한 값이나 문자열의 등장 횟수를 셉니다. `len()`은 문자 또는 원소의 개수를 셉니다. 조건문은 위에서부터 검사하므로, 없는 키·잘못된 범위 등을 먼저 확인합니다.

**입력 예시**

```text
1 2
```

**현재 작성 코드**

```python
seats = [["O", "O", "X"], ["X", "O", "O"]]

row, col = map(int, input("Row column: ").split())

if not 1 <= row <= len(seats):
    print(f'없는 좌석')
elif not 1 <= col <= len(seats[row - 1]):
    print(f'없는 좌석')
elif seats[row - 1][col - 1] == 'X':
    print(f'이미 예약된 좌석')
else:
    seats[row - 1][col - 1] = 'X'
    print(f'예약 완료')
empty = seats[0].count('O') + seats[1].count('O')
print(f'빈자리: {empty}')
print(f'{seats}')
```

**실행 결과**

```text
예약 완료
빈자리: 3
[['O', 'X', 'X'], ['X', 'O', 'O']]
```

</details>

<!-- EXERCISE_REVIEW_END -->
