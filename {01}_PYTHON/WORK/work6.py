# ==================================================================
# PYTHON 함수 연습 2단계 — 17문제 (키워드 인자 · **kwargs · 범위 · 재귀 · lambda · 파일 입출력)
# 문제에 적힌 함수 이름 그대로 함수를 만들고, 호출해서 출력 예와 비교하세요.
# ==================================================================

# ==================================================================
# 공통 입력 규칙
# - 각 문제에서 input()으로 입력받고, 잘못된 값은 안내 후 같은 항목을 다시 입력받습니다.
# - 이름, 도시 등은 앞뒤 공백을 제거합니다. 빈 값이나 중간에 탭 같은 제어 문자가 들어간 값은 다시 입력받습니다.
# - 정수는 0~9로 이루어진 숫자 앞에 + 또는 - 부호를 붙일 수 있습니다.
#   re.fullmatch(r'[+-]?[0-9]+', 값)은 입력 전체가 이 형식인지 검사합니다.
#   문자, 소수, 지수 표기, 쉼표, 밑줄은 허용하지 않습니다. 너무 긴 수는 int() 변환 오류를 처리합니다.
# - 정수를 여러 개 받을 때는 공백으로 나누고, 문제에 지정된 개수와 범위를 검사합니다.
# - '이름 점수'는 두 항목을 받습니다. 이름에는 문자가 하나 이상 있어야 하고, 점수는 정수입니다.
# - 문제의 풀이에서 판정할 값도 입력받습니다. 예를 들어 8번의 120점과 15번의 % 및 0을 허용합니다.
# ==================================================================
import re
from pathlib import Path


# ## (1) 키워드 인자로 호출하기
# ##     - 이름, 나이, 도시를 받아 '홍길동 (20세) - 대구' 형식으로 출력하는 함수 profile(name, age, city) 를 만듭니다.
# ##     - 도시, 나이, 이름 순서로 한 줄에 하나씩 입력받습니다. 입력 순서가 매개변수 순서와 다르므로 키워드 인자로 호출합니다.
# ##     - 이름만 위치 인자로, 나머지는 키워드 인자로 넘겨 나이를 1 더한 내용을 한 번 더 출력합니다.
# ##     입력 예 1:
# ##         대구
# ##         20
# ##         홍길동
# ##     출력 예 1:
# ##         홍길동 (20세) - 대구
# ##         홍길동 (21세) - 대구
# ##     입력 예 2:
# ##         Seoul
# ##         31
# ##         Jane
# ##     출력 예 2:
# ##         Jane (31세) - Seoul
# ##         Jane (32세) - Seoul
# ## ----------------------------------------------------------------

def profile(name, age, city):
    print(f'{name} ({age}세) - {city}')


# 입력 준비
while True:
    city = input('도시: ').strip()
    if not city:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not city.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

while True:
    age_text = input('나이(0 이상 정수 하나): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', age_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        age = int(age_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if age < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break

while True:
    name = input('이름: ').strip()
    if not name:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not name.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

profile(city=city, age=age, name=name)
profile(name, age=age + 1, city=city)


# ## (2) 기본값을 건너뛰고 지정하기
# ##     - 가격, 할인율(기본값 10), 쿠폰 금액(기본값 0)을 받아 '가격 × (100 - 할인율) // 100 - 쿠폰' 을 돌려주는 함수 pay(price, rate, coupon) 를 만듭니다.
# ##     - 가격과 쿠폰 금액을 한 줄에 하나씩 입력받습니다.
# ##     - ① 가격만  ② 가격과 쿠폰(할인율은 기본값 그대로)  ③ 할인율 20 과 쿠폰  — 세 가지 호출 결과를 차례로 출력합니다.
# ##     입력 예 1:
# ##         20000
# ##         1000
# ##     출력 예 1:
# ##         18000
# ##         17000
# ##         15000
# ##     입력 예 2:
# ##         5500
# ##         500
# ##     출력 예 2:
# ##         4950
# ##         4450
# ##         3900
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    price_text = input('가격(0 이상 정수 하나): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', price_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        price = int(price_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if price < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break

while True:
    coupon_text = input('쿠폰 금액(0 이상 정수 하나): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', coupon_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        coupon = int(coupon_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if coupon < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break

def pay(price, rate=10, coupon=0):
    return price * (100 - rate) // 100 - coupon


print(pay(price))
print(pay(price, coupon=coupon))
print(pay(price, rate=20, coupon=coupon))


# ## (3) 이름 붙은 인자를 몇 개든 받기
# ##     - 이름이 붙은 인자를 몇 개든 받아 '이름: 값' 을 한 줄씩 출력하고, 받은 인자의 개수를 돌려주는 함수 show 를 만듭니다.
# ##     - 이름, 나이, 도시를 한 줄에 하나씩 입력받아 show(name=…, age=…, city=…) 로 호출하고 '항목 3개' 형식으로 개수를 출력합니다.
# ##     - 이름 하나만 넘겨 한 번 더 호출하고 개수를 출력합니다.
# ##     입력 예:
# ##         홍길동
# ##         20
# ##         대구
# ##     출력 예:
# ##         name: 홍길동
# ##         age: 20
# ##         city: 대구
# ##         항목 3개
# ##         name: 홍길동
# ##         항목 1개
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    name = input('이름: ').strip()
    if not name:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not name.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

while True:
    age_text = input('나이(0 이상 정수 하나): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', age_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        age = int(age_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if age < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break

while True:
    city = input('도시: ').strip()
    if not city:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not city.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

def show(**items):
    for key, value in items.items():
        print(f'{key}: {value}')
    return len(items)


print(f'항목 {show(name=name, age=age, city=city)}개')
print(f'항목 {show(name=name)}개')


# ## (4) 가변 인자와 키워드 가변 인자 함께 쓰기
# ##     - 수를 몇 개든 받아 합을 돌려주는 함수 total 을 만듭니다. 이름 붙은 옵션도 몇 개든 받습니다.
# ##     - 옵션 bonus 가 있으면 합에 그 값을 더하고, 옵션 double 이 True 이면 마지막에 2 배 합니다.
# ##     - 정수 세 개와 보너스 점수를 한 줄에 하나씩 입력받아 ① 세 수만  ② bonus 추가  ③ bonus 와 double=True — 결과를 차례로 출력합니다.
# ##     입력 예:
# ##         10
# ##         20
# ##         30
# ##         5
# ##     출력 예:
# ##         60
# ##         65
# ##         130
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    num1_text = input('첫 번째 정수: ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', num1_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        num1 = int(num1_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

while True:
    num2_text = input('두 번째 정수: ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', num2_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        num2 = int(num2_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

while True:
    num3_text = input('세 번째 정수: ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', num3_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        num3 = int(num3_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

while True:
    bonus_text = input('보너스 정수: ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', bonus_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        bonus = int(bonus_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

def total(*numbers, **options):
    result = sum(numbers) + options.get('bonus', 0)
    return result * 2 if options.get('double', False) else result


print(total(num1, num2, num3))
print(total(num1, num2, num3, bonus=bonus))
print(total(num1, num2, num3, bonus=bonus, double=True))

# ## (5) 리스트를 풀어서 넘기기
# ##     - 가로, 세로, 높이를 받아 부피를 돌려주는 함수 volume(w, h, d) 를 만듭니다.
# ##     - 정수 세 개를 한 줄에 공백으로 구분해 입력받아 리스트로 만듭니다.
# ##     - 리스트를 풀어서 '3 x 4 x 5' 형식으로 출력하고, 같은 리스트를 풀어서 volume 에 넘긴 결과를 출력합니다. (nums[0] 처럼 하나씩 꺼내지 않습니다)
# ##     입력 예 1: 3 4 5
# ##     출력 예 1:
# ##         3 x 4 x 5
# ##         60
# ##     입력 예 2: 10 2 7
# ##     출력 예 2:
# ##         10 x 2 x 7
# ##         140
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    parts = input('가로 세로 높이(정수 정확히 3개): ').split()
    if len(parts) != 3:
        print('입력 오류: 정수 3개를 정확히 입력하세요.')
        continue
    if any(re.fullmatch(r'[+-]?[0-9]+', part) is None for part in parts):
        print('입력 오류: 정수만 입력하세요. 문자·소수·쉼표는 사용할 수 없습니다.')
        continue
    try:
        nums = [int(part) for part in parts]
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

# TODO: volume 함수와 리스트 언패킹을 사용한 출력을 작성하세요.
def volume(w, h, d):
    return w * h * d

print(*nums, sep=' x ')
print(volume(*nums))  


# ## (6) 딕셔너리를 풀어서 넘기기
# ##     - 이름, 나이, 도시(기본값 '서울')를 받아 '홍길동 / 20세 / 서울' 형식의 문자열을 돌려주는 함수 intro 를 만듭니다.
# ##     - 이름과 나이를 입력받아 딕셔너리 person 을 만들고, 딕셔너리를 풀어서 intro 에 넘긴 결과를 출력합니다.
# ##     - 도시를 입력받아 person 에 'city' 로 추가한 뒤 같은 방법으로 한 번 더 출력합니다.
# ##     입력 예:
# ##         홍길동
# ##         20
# ##         대구
# ##     출력 예:
# ##         홍길동 / 20세 / 서울
# ##         홍길동 / 20세 / 대구
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    name = input('이름: ').strip()
    if not name:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not name.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

while True:
    age_text = input('나이(0 이상 정수 하나): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', age_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        age = int(age_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if age < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break


def intro(name, age, city = 'seoul'):
    return f'{name} / {age}세 / {city}'

person = {'name': name, 'age': age}
print(intro(**person))


while True:
    city = input('도시: ').strip()
    if not city:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not city.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break


person['city'] = city
print(intro(**person))

# ## (7) 기본값 None 으로 새 리스트 만들기
# ##     - 물건과 상자(리스트)를 받아 상자에 물건을 넣고 그 상자를 돌려주는 함수 add_item(item, box) 를 만듭니다. 상자를 넘기지 않으면 매번 새 빈 상자를 만들어 사용합니다.
# ##     - 물건 세 개를 입력받습니다. 첫째와 둘째는 상자 없이 호출해 a, b 에 담고, 셋째는 상자 a 를 넘겨 c 에 담습니다.
# ##     - a, b 를 출력하고 c 와 a 가 같은 리스트인지(True / False) 출력합니다.
# ##     입력 예:
# ##         사과
# ##         바나나
# ##         포도
# ##     출력 예:
# ##         ['사과', '포도']
# ##         ['바나나']
# ##         True
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    item1 = input('첫 번째 물건: ').strip()
    if not item1:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not item1.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

while True:
    item2 = input('두 번째 물건: ').strip()
    if not item2:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not item2.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

while True:
    item3 = input('세 번째 물건: ').strip()
    if not item3:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not item3.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

def add_item(item, box=None):
    if box is None:
        box = []
    box.append(item)
    return box


a = add_item(item1)
b = add_item(item2)
c = add_item(item3, a)

print(a)
print(b)
print(c is a)


    

# ## (8) return 으로 일찍 끝내기
# ##     - 점수를 받아 등급을 돌려주는 함수 grade 를 만듭니다. 0 ~ 100 을 벗어나면 '입력 오류', 90 이상 A, 80 이상 B, 70 이상 C, 그 밖에는 F 입니다.
# ##     - 함수 안에서 elif 와 else 를 쓰지 않고, 조건에 맞으면 바로 돌려주는 방식으로 만듭니다.
# ##     - 점수를 입력받아 grade 가 돌려준 값을 출력합니다.
# ##     입력 예 1: 95
# ##     출력 예 1: A
# ##     입력 예 2: 73
# ##     출력 예 2: C
# ##     입력 예 3: 120
# ##     출력 예 3: 입력 오류
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
# 120 같은 범위 밖 점수도 grade가 직접 판정해야 하므로 입력을 허용합니다.
while True:
    score_text = input('점수(정수 하나, 범위 밖 점수도 검사 가능): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', score_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        score = int(score_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

def grade(score):
    if score < 0 or score > 100:
        return '입력 오류'
    if score >= 90:
        return 'A'
    if score >= 80:
        return 'B'
    if score >= 70:
        return 'C'
    return 'F'


print(grade(score))


# ## (9) 전역 변수를 바꾸는 함수
# ##     - 전역 변수 count 를 0 으로 만듭니다.
# ##     - 이름을 받아 count 를 1 늘리고 '1번째 손님 홍길동' 형식의 문자열을 돌려주는 함수 visit 를 만듭니다. count 는 매개변수로 받지 않습니다.
# ##     - 손님 수 n 과 이름 n 개를 한 줄에 하나씩 입력받아 visit 의 결과를 출력하고, 마지막에 '전체 손님 수: n' 을 출력합니다.
# ##     입력 예:
# ##         3
# ##         홍길동
# ##         김철수
# ##         이영희
# ##     출력 예:
# ##         1번째 손님 홍길동
# ##         2번째 손님 김철수
# ##         3번째 손님 이영희
# ##         전체 손님 수: 3
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
count = 0  # visit 함수가 사용할 전역변수의 초기값
while True:
    n_text = input('손님 수(0 이상 정수 하나): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', n_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        n = int(n_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if n < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break

names = []
for index in range(n):
    while True:
        name = input(f'{index + 1}번째 손님 이름: ').strip()
        if not name:
            print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
            continue
        if not name.isprintable():
            print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
            continue
        break
    names.append(name)

def visit(name):
    global count
    count += 1
    return f'{count}번째 손님 {name}'


for name in names:
    print(visit(name))

print(f'전체 손님 수: {count}')


# ## (10) 원본을 바꾸는 함수, 새로 만드는 함수
# ##     - 리스트를 받아 모든 값을 2 배 한 새 리스트를 돌려주는 함수 doubled 를 만듭니다. 받은 리스트는 바꾸지 않습니다.
# ##     - 리스트를 받아 그 리스트 자체의 값을 모두 2 배로 바꾸는 함수 double_all 을 만듭니다. 돌려주는 값은 없습니다.
# ##     - 정수들을 한 줄로 입력받아 data 로 만들고 ① new = doubled(data) 후 data 와 new 출력  ② double_all(data) 후 data 출력  ③ data == new 와 data is new 출력
# ##     입력 예: 1 2 3
# ##     출력 예:
# ##         [1, 2, 3] [2, 4, 6]
# ##         [2, 4, 6]
# ##         True False
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    parts = input('정수들(한 개 이상, 공백 구분): ').split()
    if not parts:
        print('입력 오류: 정수를 한 개 이상 입력하세요.')
        continue
    if any(re.fullmatch(r'[+-]?[0-9]+', part) is None for part in parts):
        print('입력 오류: 정수만 입력하세요. 문자·소수·쉼표는 사용할 수 없습니다.')
        continue
    try:
        data = [int(part) for part in parts]
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

def doubled(nums):
    return [num * 2 for num in nums]


def double_all(nums):
    for index, num in enumerate(nums):
        nums[index] = num * 2


new = doubled(data)
print(data, new)

double_all(data)
print(data)
print(data == new, data is new)


# ## (11) 함수를 인자로 넘기기
# ##     - 수에 3 을 더해 돌려주는 함수 add3 과, 2 배 해서 돌려주는 함수 double 을 만듭니다.
# ##     - 함수와 수를 받아, 그 함수를 수에 두 번 연속 적용한 결과를 돌려주는 함수 apply_twice(func, x) 를 만듭니다.
# ##     - 정수를 입력받아 apply_twice 에 add3 을 넘긴 결과와 double 을 넘긴 결과를 차례로 출력합니다.
# ##     입력 예 1: 5
# ##     출력 예 1:
# ##         11
# ##         20
# ##     입력 예 2: -2
# ##     출력 예 2:
# ##         4
# ##         -8
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    num_text = input('정수 하나: ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', num_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        num = int(num_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

def add3(num):
    return num + 3

def double(num):
    return num * 2

def apply_twice(func, x):
    return func(func(x))

print(apply_twice(add3, num ))
print(apply_twice(double, num ))

# ## (12) 재귀 함수로 자릿수 더하기
# ##     - 0 이상의 정수를 받아 각 자리 숫자의 합을 돌려주는 함수 digit_sum 을 만듭니다.
# ##     - 반복문을 쓰지 않고, 함수가 자기 자신을 호출하는 방식으로 만듭니다.
# ##     - 정수를 입력받아 digit_sum 의 결과를 출력합니다.
# ##     입력 예 1: 1234
# ##     출력 예 1: 10
# ##     입력 예 2: 7
# ##     출력 예 2: 7
# ##     입력 예 3: 99999
# ##     출력 예 3: 45
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    num_text = input('0 이상 정수 하나: ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', num_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        num = int(num_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if num < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break

def digit_sum(n):
    if n < 10:
        return n 
    return n % 10 + digit_sum(n // 10)

print(digit_sum(num))

# ## (13) lambda 로 정렬 기준 정하기
# ##     - 학생 수 n 을 입력받고, 이어서 '이름 점수' 를 n 줄 입력받아 (이름, 점수) 튜플의 리스트를 만듭니다.
# ##     - 점수가 높은 순서로, 점수가 같으면 이름의 가나다순으로 정렬합니다. 정렬 기준은 lambda 로 만듭니다.
# ##     - 정렬한 순서대로 '이름 점수' 를 한 줄씩 출력합니다.
# ##     입력 예:
# ##         4
# ##         민수 85
# ##         지수 92
# ##         영희 85
# ##         철수 70
# ##     출력 예:
# ##         지수 92
# ##         민수 85
# ##         영희 85
# ##         철수 70
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    n_text = input('학생 수(0 이상 정수 하나): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', n_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        n = int(n_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    if n < 0:
        print('입력 오류: 0 이상의 정수만 입력하세요.')
        continue
    break

students = []
for index in range(n):
    while True:
        parts = input(f'{index + 1}번째 학생 이름 점수(두 항목): ').split()
        if len(parts) != 2:
            print(f'입력 오류: 이름과 점수 두 항목만 입력하세요. 현재 {len(parts)}개입니다.')
            continue
        name, score_text = parts
        if not name.isprintable() or not any(char.isalpha() for char in name):
            print('입력 오류: 이름에는 문자가 하나 이상 있어야 합니다.')
            continue
        if re.fullmatch(r'[+-]?[0-9]+', score_text) is None:
            print('입력 오류: 점수는 정수로 입력하세요.')
            continue
        try:
            score = int(score_text)
        except ValueError:
            print('입력 오류: 점수가 너무 길어 정수로 변환할 수 없습니다.')
            continue
        students.append((name, score))
        break

students.sort(key=lambda student: (-student[1], student[0]))
for name, score in students:
    print(name, score)


# ## (14) lambda 로 고르고 바꾸기
# ##     - 정수들을 한 줄에 공백으로 구분해 입력받습니다.
# ##     - 짝수만 고른 리스트와, 그 짝수들을 각각 제곱한 리스트를 만듭니다. 반복문을 쓰지 않고, 고르는 기준과 바꾸는 방법을 lambda 로 만듭니다.
# ##     - 짝수 리스트, 제곱 리스트, 제곱의 합을 한 줄씩 출력합니다.
# ##     입력 예 1: 1 2 3 4 5 6
# ##     출력 예 1:
# ##         [2, 4, 6]
# ##         [4, 16, 36]
# ##         56
# ##     입력 예 2: 7 10 3
# ##     출력 예 2:
# ##         [10]
# ##         [100]
# ##         100
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    parts = input('정수들(한 개 이상, 공백 구분): ').split()
    if not parts:
        print('입력 오류: 정수를 한 개 이상 입력하세요.')
        continue
    if any(re.fullmatch(r'[+-]?[0-9]+', part) is None for part in parts):
        print('입력 오류: 정수만 입력하세요. 문자·소수·쉼표는 사용할 수 없습니다.')
        continue
    try:
        nums = [int(part) for part in parts]
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

# 입력 검증에는 반복문을 쓰고, 짝수 고르기와 제곱에는 반복문을 쓰지 않습니다.
evens = list(filter(lambda x: x % 2 == 0, nums))
squares = (list(map(lambda x: x ** 2 , evens)))

print(evens)
print(squares)
print(sum(squares))

# ## (15) lambda 를 담은 딕셔너리 계산기
# ##     - '+', '-', '*', '/' 를 키로, 두 수를 계산하는 lambda 를 값으로 하는 딕셔너리 ops 를 만듭니다. 나눗셈은 나누는 수가 0 이면 '0 으로 나눌 수 없습니다' 를 돌려줍니다.
# ##     - 정수, 연산자, 정수를 한 줄에 하나씩 입력받습니다.
# ##     - 연산자가 ops 에 있으면 계산 결과를, 없으면 '지원하지 않는 연산자' 를 출력합니다. (연산자마다 if 문으로 나누지 않습니다)
# ##     입력 예 1:
# ##         12
# ##         /
# ##         4
# ##     출력 예 1: 3.0
# ##     입력 예 2:
# ##         5
# ##         /
# ##         0
# ##     출력 예 2: 0 으로 나눌 수 없습니다
# ##     입력 예 3:
# ##         3
# ##         %
# ##         2
# ##     출력 예 3: 지원하지 않는 연산자
# ## ----------------------------------------------------------------

# 입력 준비 — 아래 TODO에서 문제 풀이를 작성하세요.
while True:
    first_text = input('첫 번째 정수: ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', first_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        first = int(first_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

# % 등도 입력받아야 지원하지 않는 연산자라는 결과를 연습할 수 있습니다.
while True:
    operator = input('연산자: ').strip()
    if not operator:
        print('입력 오류: 빈 값은 사용할 수 없습니다. 다시 입력하세요.')
        continue
    if not operator.isprintable():
        print('입력 오류: 탭 등 제어 문자는 사용할 수 없습니다.')
        continue
    break

while True:
    second_text = input('두 번째 정수(0도 허용): ').strip()
    if re.fullmatch(r'[+-]?[0-9]+', second_text) is None:
        print('입력 오류: 정수 하나를 입력하세요.')
        continue
    try:
        second = int(second_text)
    except ValueError:
        print('입력 오류: 숫자가 너무 길어 정수로 변환할 수 없습니다.')
        continue
    break

# TODO: ops 딕셔너리를 작성하고 연산자 존재 여부와 계산 결과를 출력하세요.
ops = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: '0 으로 나눌 수 없습니다' if b == 0 else a / b,
}

if operator in ops:
    print(ops[operator](first, second))
else:
    print('지원하지 않는 연산자')


# ## (16) 성적 관리 프로그램
# ##     - (이름, 점수) 튜플을 담을 빈 리스트 students를 만듭니다.
# ##     - 메뉴를 출력하고 번호를 입력받는 과정을 5(종료)를 선택할 때까지 반복합니다.
# ##     - 1(학생 추가): 이름과 점수를 한 줄에 하나씩 입력받습니다.
# ##       add_student(students, name, score)로 리스트에 추가하고 '민수 추가' 형식으로 출력합니다.
# ##     - 2(전체 목록), 3(점수순): show(students, title)로 목록을 출력합니다.
# ##       첫 줄에 '[제목]'을 출력하고, 학생마다 '이름 점수'를 한 줄씩 출력합니다.
# ##       학생이 없으면 제목 다음에 '등록된 학생이 없습니다'를 출력합니다.
# ##       title의 기본값은 '전체 목록'입니다. 3번에서는 점수가 높은 순으로 정렬한 리스트와
# ##       title='점수순'을 넘깁니다.
# ##     - 4(성적 통계): stats(students)는 최고 점수, 최저 점수, 평균을 함께 반환합니다.
# ##       평균을 소수 첫째 자리까지 반올림해 '최고 92 / 최저 85 / 평균 88.5' 형식으로 출력합니다.
# ##       학생이 없으면 '등록된 학생이 없습니다'를 출력합니다.
# ##     - 5(종료): '종료합니다'를 출력하고 반복을 끝냅니다.
# ##       그 밖의 번호에는 '1 ~ 5 중에서 고르세요'를 출력합니다.
# ## ----------------------------------------------------------------

students = []

def add_student(students, name, score):
    students.append((name, score))

def show(students, title='전체 목록'):
    print(f'[{title}]')
    if not students:
        print('등록된 학생이 없습니다')
        return
    for name, score in students:
        print(name, score)

def stats(students):
    if not students:
        return None
    scores = [score for _, score in students]
    return max(scores), min(scores), sum(scores) / len(scores)


while True:
    print('1. 학생 추가\n2. 전체 목록\n3. 점수순\n4. 성적 통계\n5. 종료')
    choice = input('메뉴 번호 (1~5): ').strip()
    if choice == '1':
        name = input('이름: ').strip()
        try:
            score = int(input('점수: '))
        except ValueError:
            print('점수는 정수로 입력하세요')
            continue
        add_student(students, name, score)
        print(f'{name} 추가')
    elif choice == '2':
        show(students)
    elif choice == '3':
        ordered = sorted(students, key=lambda student: student[1], reverse=True)
        show(ordered, title='점수순')
    elif choice == '4':
        result = stats(students)
        if result is None:
            print('등록된 학생이 없습니다')
        else:
            score_max, score_min, score_avg = result
            print(f'최고 {score_max} / 최저 {score_min} / 평균 {score_avg:.1f}')
    elif choice == '5':
        print('종료합니다')
        break
    else:
        print('1 ~ 5 중에서 고르세요')

# ## (17) 성적 관리 프로그램 - 파일 입출력 기능 추가
# ##     - 프로그램에서 학생 이름과 점수를 입력받아 텍스트 파일에 저장하고,
# ##       다음 실행에서 직접 만든 파일을 불러오는 프로그램을 작성합니다.
# ##     - 16번의 add_student(), show(), stats()를 재사용합니다.
# ##     - DAY07 ex_file03.py의 읽기와 ex_file04.py의 이어쓰기를 참고합니다.
# ##     - 제공되는 입력 파일은 없습니다. 첫 학생을 등록할 때 프로그램이
# ##       현재 스크립트 옆에 students.txt를 자동으로 만듭니다.
# ##       이후 등록은 같은 파일 끝에 학생 한 명당 한 줄씩 UTF-8로 저장합니다.
# ##       이름과 점수 사이는 탭 하나로 구분합니다. 예: 민수\t85\n
# ##     - 처음 실행해 파일이 없으면 빈 목록으로 시작합니다.
# ##       학생을 추가할 때 한 줄을 저장하고, 재실행하면 이전 등록 순서대로 읽어옵니다.
# ##
# ##     STEP 1. load_students(file_path)를 완성합니다.
# ##       힌트: with open(file_path, 'rt', encoding='utf-8')으로 한 줄씩 읽습니다.
# ##       빈 줄은 건너뛰고, line.rstrip('\n').split('\t')으로 이름과 점수를 나눕니다.
# ##       점수를 int()로 바꾼 뒤 (이름, 점수) 튜플을 리스트에 추가합니다.
# ##       FileNotFoundError가 발생하면 빈 리스트를 반환합니다.
# ##
# ##     STEP 2. append_student(file_path, name, score)를 완성합니다.
# ##       힌트: with open(file_path, 'at', encoding='utf-8')을 사용하면
# ##       파일이 없을 때 생성하고, 있으면 기존 내용 뒤에 추가합니다.
# ##       f-string으로 이름, 탭, 점수, 줄바꿈을 만들어 write()에 전달합니다.
# ##
# ##     STEP 3. 저장과 불러오기를 확인합니다.
# ##       첫 실행에서 16번을 종료하고, 17번에서 2를 선택해 빈 목록을 확인합니다.
# ##       이어서 1 → 민수 → 85 → 1 → 김 영희 → 92 → 5를 입력합니다.
# ##       스크립트 옆에 생성된 students.txt를 열어 학생 두 명이 기록됐는지 확인합니다.
# ##       재실행 후 16번을 종료하고, 학생을 다시 입력하지 않고 17번에서 2를 선택하면
# ##       저장된 두 학생이 등록 순서대로
# ##       출력됩니다. 3을 선택하면 김 영희가 먼저, 4를 선택하면
# ##       '최고 92 / 최저 85 / 평균 88.5'가 출력됩니다.
# ## ----------------------------------------------------------------

def load_students(file_path):
    students = []
    try:
        with open(file_path, 'rt', encoding='utf-8') as file:
            for line in file:
                if line == '\n':
                    continue
                name, score = line.split('\t')
                students.append((name, int(score)))
    except FileNotFoundError:
        return []
    return students


def append_student(file_path, name, score):
    with open(file_path, 'at', encoding='utf-8') as file:
        file.write(f'{name}\t{score}\n')


# 입력과 메뉴는 제공됩니다. 위의 파일 입출력 함수 두 개를 완성하세요.
students_path = Path(__file__).with_name('students.txt')
students = load_students(students_path)

while True:
    print('[17번 성적 관리]\n1. 학생 추가\n2. 전체 목록\n3. 점수순\n4. 성적 통계\n5. 종료')
    choice = input('메뉴 번호 (1~5): ').strip()

    if choice == '1':
        while True:
            name = input('이름: ').strip()
            if name.isprintable() and any(char.isalpha() for char in name):
                break
            print('이름에는 문자가 하나 이상 있어야 하며 제어 문자는 입력할 수 없습니다.')

        while True:
            score_text = input('점수: ').strip()
            if re.fullmatch(r'[+-]?[0-9]+', score_text):
                try:
                    score = int(score_text)
                    break
                except ValueError:
                    pass
            print('점수는 정수로 입력하세요.')

        append_student(students_path, name, score)
        add_student(students, name, score)
        print(f'{name} 추가')
    elif choice == '2':
        show(students)
    elif choice == '3':
        ordered = sorted(students, key=lambda student: student[1], reverse=True)
        show(ordered, title='점수순')
    elif choice == '4':
        result = stats(students)
        if result is None:
            print('등록된 학생이 없습니다')
        else:
            score_max, score_min, score_avg = result
            print(f'최고 {score_max} / 최저 {score_min} / 평균 {score_avg:.1f}')
    elif choice == '5':
        print('종료합니다')
        break
    else:
        print('1 ~ 5 중에서 고르세요')


## ----------------------------------------------------------------------------------
## (18) - 계산기

num1, num2 = 0, 0


def print_menu():
    print("=" * 20)
    print(f"{'메뉴':^18}")
    print("=" * 20)
    print("1. 입력")
    print("2. 덧셈")
    print("3. 뺄셈")
    print("4. 곱셈")
    print("5. 나눗셈")
    print("6. 종료")
    print("=" * 20)


def add(num1, num2):
    print(num1 + num2)


def sub(num1, num2):
    print(num1 - num2)


def mul(num1, num2):
    print(num1 * num2)


def div(num1, num2):
    if num2 == 0:
        print("0으로 나눌 수 없습니다.")
        return
    print(num1 / num2)


def nums():
    while True:
        parts = input("정수 2개 입력(예: 10 40): ").split()
        if len(parts) != 2:
            print("정수를 정확히 2개 입력하세요.")
            continue
        try:
            return int(parts[0]), int(parts[1])
        except ValueError:
            print("두 값 모두 정수로 입력하세요.")


while True:
    print_menu()
    select_menu = input("메뉴 선택(1~6): ").strip()
    if select_menu == '1':
        num1, num2 = nums()
    elif select_menu == '2':
        add(num1, num2)
    elif select_menu == '3':
        sub(num1, num2)
    elif select_menu == '4':
        mul(num1, num2)
    elif select_menu == '5':
        div(num1, num2)
    elif select_menu == '6':
        print("종료합니다.")
        break
    else:
        print("1~6 중에서 선택하세요.")
