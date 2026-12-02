# ==================================================================
# PYTHON 연습 3단계 — 컨테이너 자료형 · range() · 조건문
# 반복문 없이 풉니다. 입력 → 처리 → 출력 순서를 먼저 글로 적어 본 뒤 코드를 쓰세요.
# ==================================================================


# ##################################################################
# 연습 01 · List · Tuple  (회전 · 순위 · 좌표 계산)
# ##################################################################

# ## (1) 리스트 회전
# ##     - 첫 줄에 단어들, 둘째 줄에 칸 수 k 를 입력받습니다. (k 는 리스트 길이보다 클 수 있음)
# ##     - 리스트를 오른쪽으로 k 칸 돌린 결과를 출력합니다. (맨 뒤의 값이 맨 앞으로 옴)
# ##     - 돌린 결과가 원래 리스트와 같은지 True / False 로 출력합니다.
# ##     입력 예 1:
# ##         가 나 다 라 마
# ##         2
# ##     출력 예 1:
# ##         ['라', '마', '가', '나', '다']
# ##         False
# ##     입력 예 2:
# ##         x y z
# ##         3
# ##     출력 예 2:
# ##         ['x', 'y', 'z']
# ##         True
# ## ----------------------------------------------------------------

# Input only; write the solution below.
words = input("Words: ").split()
k = int(input("Rotation count: "))

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
# k가 길이의 배수이면 0칸 회전한다. 빈 입력도 안전하게 처리.
if words:
    shift = k % len(words)
    rotated = words[-shift:] + words[:-shift]
else:
    rotated = []
print(f'{rotated}')
print(f'{rotated == words}')


# ## (2) 두 번째로 큰 값
# ##     - 정수 하나를 입력받아 nums 의 맨 뒤에 추가합니다.
# ##     - nums 의 서로 다른 값 중 두 번째로 큰 값을 출력합니다.
# ##     - 그 값이 nums 에서 처음 나오는 위치(인덱스)와 나온 횟수를 출력합니다.
# ##     입력 예 1: 7
# ##     출력 예 1:
# ##         두 번째로 큰 값: 7
# ##         위치: 6
# ##         횟수: 1
# ##     입력 예 2: 10
# ##     출력 예 2:
# ##         두 번째로 큰 값: 9
# ##         위치: 1
# ##         횟수: 2
# ## ----------------------------------------------------------------
nums = [5, 9, 3, 9, 5, 1]

# Input only; write the solution below.
num = int(input("Integer: "))

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
nums.append(num)
second = sorted(set(nums), reverse=True)[1]
print(f'두 번째로 큰 값: {second}')
print(f'위치: {nums.index(second)}')
print(f'횟수: {nums.count(second)}')


# ## (3) 두 점 사이
# ##     - 두 점의 좌표 'x y' 를 한 줄씩 입력받아 튜플 p1, p2 로 만듭니다. (정수)
# ##     - 두 점의 가운데 점을 튜플로 출력합니다.
# ##     - 가로 거리와 세로 거리를 튜플로 출력하고, 그 둘의 합을 출력합니다.
# ##     입력 예 1:
# ##         1 2
# ##         5 10
# ##     출력 예 1:
# ##         (3.0, 6.0)
# ##         (4, 8)
# ##         거리 합: 12
# ##     입력 예 2:
# ##         0 0
# ##         -3 4
# ##     출력 예 2:
# ##         (-1.5, 2.0)
# ##         (3, 4)
# ##         거리 합: 7
# ## ----------------------------------------------------------------

# Input only; write the solution below.
p1 = tuple(map(int, input("Point 1 (x y): ").split()))
p2 = tuple(map(int, input("Point 2 (x y): ").split()))

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
x1, y1 = p1
x2, y2 = p2
midpoint = ((x1 + x2) / 2, (y1 + y2) / 2)
distances = (abs(x1 - x2), abs(y1 - y2))
print(f'{midpoint}')
print(f'{distances}')
print(f'거리 합: {sum(distances)}')


# ##################################################################
# 연습 02 · Str  (나누기 · 붙이기 · 형식 바꾸기 · 계산)
# ##################################################################

# ## (1) 카드 번호 가리기
# ##     - '1234-5678-9012-3456' 형식의 카드 번호를 입력받습니다.
# ##     - 가운데 두 묶음의 숫자를 모두 * 로 바꿔 출력합니다.
# ##     - '-' 를 뺀 숫자의 개수를 출력합니다.
# ##     입력 예 1: 1234-5678-9012-3456
# ##     출력 예 1:
# ##         1234-****-****-3456
# ##         16 자리
# ##     입력 예 2: 0000-1111-2222-3333
# ##     출력 예 2:
# ##         0000-****-****-3333
# ##         16 자리
# ## ----------------------------------------------------------------

# Input only; write the solution below.
card = input("Card number: ")

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
first, middle1, middle2, last = card.split('-')
print(f'{first}-{"*" * len(middle1)}-{"*" * len(middle2)}-{last}')
print(f'{len(card.replace("-", ""))} 자리')


# ## (2) 단어 순서 뒤집기
# ##     - 문장을 입력받습니다. (단어 2개 이상, 공백 구분)
# ##     - 단어의 순서를 거꾸로 한 문장을 출력합니다. (각 단어의 글자는 그대로)
# ##     - 첫 단어와 마지막 단어만 서로 바꾼 문장을 출력합니다.
# ##     입력 예 1: 나는 오늘 파이썬을 배운다
# ##     출력 예 1:
# ##         배운다 파이썬을 오늘 나는
# ##         배운다 오늘 파이썬을 나는
# ##     입력 예 2: hello world
# ##     출력 예 2:
# ##         world hello
# ##         world hello
# ## ----------------------------------------------------------------

# Input only; write the solution below.
sentence = input("Sentence: ")

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
words = sentence.split()
print(' '.join(words[::-1]))
words[0], words[-1] = words[-1], words[0]
print(' '.join(words))


# ## (3) 파일 경로 나누기
# ##     - '/' 로 구분된 파일 경로를 입력받습니다. (파일 이름에 점이 여러 개 있을 수 있음)
# ##     - 폴더 경로, 확장자를 뺀 파일 이름, 대문자로 바꾼 확장자를 차례로 출력합니다.
# ##     입력 예 1: data/2026/report.final.xlsx
# ##     출력 예 1:
# ##         폴더: data/2026
# ##         이름: report.final
# ##         확장자: XLSX
# ##     입력 예 2: home/a.py
# ##     출력 예 2:
# ##         폴더: home
# ##         이름: a
# ##         확장자: PY
# ## ----------------------------------------------------------------

# Input only; write the solution below.
path = input("File path: ")

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
folder, filename = path.rsplit('/', 1)
name, extension = filename.rsplit('.', 1)
print(f'폴더: {folder}')
print(f'이름: {name}')
print(f'확장자: {extension.upper()}')


# ## (4) 몇 분 뒤의 시각
# ##     - 첫 줄에 'HH:MM' 형식의 시각, 둘째 줄에 지난 시간(분)을 입력받습니다.
# ##     - 그만큼 지난 뒤의 시각을 'HH:MM' 형식으로 출력합니다. (시와 분은 항상 두 자리)
# ##     - 자정을 넘으면 00:00 부터 다시 셉니다.
# ##     입력 예 1:
# ##         09:45
# ##         30
# ##     출력 예 1: 10:15
# ##     입력 예 2:
# ##         23:50
# ##         75
# ##     출력 예 2: 01:05
# ## ----------------------------------------------------------------

# Input only; write the solution below.
hour, minute = map(int, input("HH:MM: ").split(":"))
elapsed = int(input("Elapsed minutes: "))

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
total_minutes = (hour * 60 + minute + elapsed) % (24 * 60)
new_hour, new_minute = divmod(total_minutes, 60)
print(f'{new_hour:02d}:{new_minute:02d}')


# ##################################################################
# 연습 03 · Dict · Set  (두 딕셔너리 비교 · 합치기 · 집계)
# ##################################################################

# ## (1) 두 가게 메뉴 비교
# ##     - 두 가게가 모두 파는 메뉴, A 가게에만 있는 메뉴를 각각 정렬된 리스트로 출력합니다.
# ##     - 메뉴 이름을 입력받습니다. (두 가게 모두 파는 메뉴)
# ##     - 그 메뉴의 더 싼 가격과 두 가게의 가격 차이를 출력합니다.
# ##     입력 예 1: 라면
# ##     출력 예 1:
# ##         ['라면', '우동']
# ##         ['김밥']
# ##         싼 가격: 3500
# ##         차이: 500
# ##     입력 예 2: 우동
# ##     출력 예 2:
# ##         ['라면', '우동']
# ##         ['김밥']
# ##         싼 가격: 5500
# ##         차이: 0
# ## ----------------------------------------------------------------
a = {"김밥": 3000, "라면": 4000, "우동": 5500}
b = {"라면": 3500, "우동": 5500, "돈까스": 8000}

# Input only; write the solution below.
menu = input("Menu: ")

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
print(f'{sorted(a.keys() & b.keys())}')
print(f'{sorted(a.keys() - b.keys())}')
print(f'싼 가격: {min(a[menu], b[menu])}')
print(f'차이: {abs(a[menu] - b[menu])}')


# ## (2) 두 창고의 재고
# ##     - 상품 이름을 입력받습니다.
# ##     - 두 창고에 있는 그 상품의 수량 합계를 출력합니다. (없는 창고는 0 개로 계산)
# ##     - 두 창고에 있는 상품 이름 전체(정렬된 리스트)와 전체 재고 수량을 출력합니다.
# ##     입력 예 1: 라면
# ##     출력 예 1:
# ##         라면: 8개
# ##         ['김밥', '라면', '우동']
# ##         전체: 26
# ##     입력 예 2: 피자
# ##     출력 예 2:
# ##         피자: 0개
# ##         ['김밥', '라면', '우동']
# ##         전체: 26
# ## ----------------------------------------------------------------
main = {"김밥": 10, "라면": 5}
sub = {"라면": 3, "우동": 8}

# Input only; write the solution below.
product = input("Product: ")

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
quantity = main.get(product, 0) + sub.get(product, 0)
print(f'{product}: {quantity}개')
print(f'{sorted(main.keys() | sub.keys())}')
print(f'전체: {sum(main.values()) + sum(sub.values())}')


# ## (3) 투표 집계
# ##     - 투표 결과를 한 줄로 입력받습니다. (후보 이름이 공백으로 구분되어 여러 번 나옴)
# ##     - 후보별 득표수를 {후보: 득표수} 딕셔너리로 만들어 출력합니다. (candidates 순서)
# ##     - 가장 많이 득표한 후보와 득표수를 출력합니다. (같으면 candidates 에서 앞선 후보)
# ##     입력 예 1: 가 나 나 다 나 가
# ##     출력 예 1:
# ##         {'가': 2, '나': 3, '다': 1}
# ##         당선: 나 (3표)
# ##     입력 예 2: 다 가 다 가
# ##     출력 예 2:
# ##         {'가': 2, '나': 0, '다': 2}
# ##         당선: 가 (2표)
# ## ----------------------------------------------------------------
candidates = ("가", "나", "다")

# Input only; write the solution below.
votes = input("Votes: ").split()

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
# 후보가 세 명으로 고정되어 있으므로 각 후보를 직접 센다.
first, second, third = candidates
counts = {first: votes.count(first), second: votes.count(second), third: votes.count(third)}
highest = max(counts.values())
# 동점일 때 candidates의 앞 후보를 우선한다.
if counts[first] == highest:
    winner = first
elif counts[second] == highest:
    winner = second
else:
    winner = third
print(f'{counts}')
print(f'당선: {winner} ({highest}표)')


# ##################################################################
# 연습 04 · range()  (수열 만들기 · 구간 계산)
# ##################################################################

# ## (1) 일정하게 변하는 수열
# ##     - 첫 번째 수, 간격, 개수를 한 줄로 입력받습니다. (간격은 0 이 아닌 정수, 음수 가능)
# ##     - 그 수열을 리스트로 출력합니다.
# ##     - 마지막 수와 합계를 출력합니다.
# ##     입력 예 1: 3 4 5
# ##     출력 예 1:
# ##         [3, 7, 11, 15, 19]
# ##         마지막: 19
# ##         합계: 55
# ##     입력 예 2: 10 -3 4
# ##     출력 예 2:
# ##         [10, 7, 4, 1]
# ##         마지막: 1
# ##         합계: 22
# ## ----------------------------------------------------------------

# Input only; write the solution below.
start, step, count = map(int, input("Start step count: ").split())

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
sequence = list(range(start, start + step * count, step))
print(f'{sequence}')
print(f'마지막: {sequence[-1]}')
print(f'합계: {sum(sequence)}')


# ## (2) 게시판 페이지
# ##     - 전체 글 수, 한 페이지에 보여 줄 글 수, 보고 싶은 페이지 번호를 한 줄로 입력받습니다.
# ##     - 전체 페이지 수를 출력합니다.
# ##     - 그 페이지에 나오는 글 번호(1 번부터)를 리스트로 출력합니다. 마지막 페이지는 글이 적을 수 있습니다.
# ##     입력 예 1: 23 5 2
# ##     출력 예 1:
# ##         전체 페이지: 5
# ##         [6, 7, 8, 9, 10]
# ##     입력 예 2: 23 5 5
# ##     출력 예 2:
# ##         전체 페이지: 5
# ##         [21, 22, 23]
# ## ----------------------------------------------------------------

# Input only; write the solution below.
total, page_size, page = map(int, input("Total page_size page: ").split())

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
pages = (total + page_size - 1) // page_size
first = (page - 1) * page_size + 1
last = min(page * page_size, total)
print(f'전체 페이지: {pages}')
print(f'{list(range(first, last + 1))}')


# ##################################################################
# 연습 05 · 조건문  (다중 조건 · 중첩 조건 · 조건 엮기)
# ##################################################################

# ## (1) 그 달은 며칠까지
# ##     - '연 월' 을 한 줄로 입력받습니다. (정수)
# ##     - 월이 1 ~ 12 가 아니면 '잘못된 월' 을 출력합니다.
# ##     - 그 달의 날짜 수를 '○○일' 로 출력합니다. 2 월은 윤년(4 의 배수이면서 100 의 배수가 아니거나, 400 의 배수)이면 29 일입니다.
# ##     입력 예 1: 2024 2
# ##     출력 예 1: 29일
# ##     입력 예 2: 2026 11
# ##     출력 예 2: 30일
# ## ----------------------------------------------------------------

# Input only; write the solution below.
year, month = map(int, input("Year month: ").split())

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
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


# ## (2) 학점에 + 붙이기
# ##     - 점수를 정수로 입력받습니다. (0 ~ 100)
# ##     - 90 이상 A, 80 이상 B, 70 이상 C, 60 이상 D, 나머지는 F 입니다.
# ##     - F 가 아닐 때, 점수의 일의 자리가 7 이상이거나 100 점이면 학점 뒤에 '+' 를 붙여 출력합니다.
# ##     입력 예 1: 87
# ##     출력 예 1: B+
# ##     입력 예 2: 100
# ##     출력 예 2: A+
# ## ----------------------------------------------------------------

# Input only; write the solution below.
score = int(input("Score: "))

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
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


# ## (3) 택배 요금
# ##     - '무게(kg) 지역' 을 한 줄로 입력받습니다. (지역은 일반 / 제주 / 도서)
# ##     - 무게가 10 kg 을 넘으면 '접수 불가' 를 출력합니다.
# ##     - 기본 요금은 2 kg 이하 3000 원, 5 kg 이하 4000 원, 10 kg 이하 6000 원이고, 제주는 3000 원, 도서는 5000 원이 더 붙습니다. 요금을 출력합니다.
# ##     입력 예 1: 4 제주
# ##     출력 예 1: 요금: 7000원
# ##     입력 예 2: 12 일반
# ##     출력 예 2: 접수 불가
# ## ----------------------------------------------------------------

# Input only; write the solution below.
weight, region = input("Weight region: ").split()
weight = float(weight)

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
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


# ## (4) 숫자 야구
# ##     - 서로 다른 숫자 세 개로 된 문자열을 입력받습니다. (예: 472)
# ##     - answer 와 자리와 숫자가 모두 같으면 스트라이크(S), 숫자는 있지만 자리가 다르면 볼(B) 입니다.
# ##     - 3 스트라이크는 '정답', 하나도 맞지 않으면 '아웃', 그 밖에는 '1S 2B' 형식으로 출력합니다.
# ##     입력 예 1: 472
# ##     출력 예 1: 1S 2B
# ##     입력 예 2: 135
# ##     출력 예 2: 아웃
# ## ----------------------------------------------------------------
answer = "427"

# Input only; write the solution below.
guess = input("Three different digits: ")

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
# 문제 조건: 세 숫자는 서로 다르다. bool은 합계에서 1/0으로 계산된다.
strike = sum((guess[0] == answer[0], guess[1] == answer[1], guess[2] == answer[2]))
ball = len(set(guess) & set(answer)) - strike
if strike == 3:
    print(f'정답')
elif strike == 0 and ball == 0:
    print(f'아웃')
else:
    print(f'{strike}S {ball}B')


# ##################################################################
# 연습 06 · 조건부 표현식  (문자열 만들기 · 이어 쓰기)
# ##################################################################

# ## (1) 시간 표시
# ##     - 시간을 초 단위 정수로 입력받습니다.
# ##     - 60 초 미만이면 '○○초', 60 초 이상이면 '○○분 ○○초' 로 표시합니다.
# ##     - if 문 없이 조건부 표현식으로 문자열을 만들어 출력합니다.
# ##     입력 예 1: 45
# ##     출력 예 1: 45초
# ##     입력 예 2: 200
# ##     출력 예 2: 3분 20초
# ## ----------------------------------------------------------------

# Input only; write the solution below.
seconds = int(input("Seconds: "))

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
message = f'{seconds}초' if seconds < 60 else f'{seconds // 60}분 {seconds % 60}초'
print(f'{message}')


# ## (2) 두 수 비교하기
# ##     - 정수 두 개를 한 줄로 입력받습니다.
# ##     - 두 수 사이에 알맞은 기호(>, <, =)를 넣어 '3 < 8' 형식으로 출력합니다.
# ##     - 첫 번째 수를 두 번째 수로 나눈 몫을 출력합니다. 두 번째 수가 0 이면 '계산 불가' 를 출력합니다. (if 문 없이)
# ##     입력 예 1: 17 5
# ##     출력 예 1:
# ##         17 > 5
# ##         몫: 3
# ##     입력 예 2: 4 0
# ##     출력 예 2:
# ##         4 > 0
# ##         몫: 계산 불가
# ## ----------------------------------------------------------------

# Input only; write the solution below.
a, b = map(int, input("Two integers: ").split())

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
symbol = '>' if a > b else '<' if a < b else '='
quotient = a // b if b != 0 else '계산 불가'
print(f'{a} {symbol} {b}')
print(f'몫: {quotient}')


# ##################################################################
# 연습 07 · 작은 프로그램  (컨테이너 자료형 + 조건문 종합)
# ##################################################################

# ## (1) 계산서
# ##     - '메뉴 수량 메뉴 수량' 을 한 줄로 입력받습니다. (price 에 있는 서로 다른 메뉴 두 가지)
# ##     - 메뉴별 금액과 합계를 출력합니다.
# ##     - 합계가 30000 원 이상이면 10 % 를 할인합니다. 할인 금액(없으면 0)과 결제 금액을 출력합니다.
# ##     입력 예 1: 돈까스 3 우동 2
# ##     출력 예 1:
# ##         돈까스: 24000원
# ##         우동: 10000원
# ##         합계: 34000원
# ##         할인: 3400원
# ##         결제: 30600원
# ##     입력 예 2: 김밥 2 라면 1
# ##     출력 예 2:
# ##         김밥: 6000원
# ##         라면: 4000원
# ##         합계: 10000원
# ##         할인: 0원
# ##         결제: 10000원
# ## ----------------------------------------------------------------
price = {"김밥": 3000, "라면": 4000,
         "우동": 5000, "돈까스": 8000}

# Input only; write the solution below.
menu1, quantity1, menu2, quantity2 = input("Menu quantity menu quantity: ").split()
quantity1 = int(quantity1)
quantity2 = int(quantity2)

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
amount1 = price[menu1] * quantity1
amount2 = price[menu2] * quantity2
total = amount1 + amount2
discount = total // 10 if total >= 30000 else 0
print(f'{menu1}: {amount1}원')
print(f'{menu2}: {amount2}원')
print(f'합계: {total}원')
print(f'할인: {discount}원')
print(f'결제: {total - discount}원')


# ## (2) 도서 대출과 반납
# ##     - '대출 책이름' 또는 '반납 책이름' 을 한 줄로 입력받습니다.
# ##     - books 에 없는 책이면 '없는 책' 을 출력합니다.
# ##     - 대출은 남은 권수가 있으면 1 권 줄이고 '대출 완료', 없으면 '대출 불가' 를 출력합니다. 반납은 1 권 늘리고 '반납 완료' 를 출력합니다. 마지막에 books 를 출력합니다.
# ##     입력 예 1: 대출 파이썬
# ##     출력 예 1:
# ##         대출 완료
# ##         {'파이썬': 1, '자바': 0, 'C언어': 1}
# ##     입력 예 2: 대출 자바
# ##     출력 예 2:
# ##         대출 불가
# ##         {'파이썬': 2, '자바': 0, 'C언어': 1}
# ## ----------------------------------------------------------------
books = {"파이썬": 2, "자바": 0, "C언어": 1}

# Input only; write the solution below.
action, title = input("Action book: ").split()

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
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


# ## (3) 비밀번호 강도
# ##     - 비밀번호를 입력받습니다.
# ##     - 네 가지를 검사합니다: 8 글자 이상 / 숫자 포함 / 영어 대문자 포함 / 영어 소문자 포함.
# ##     - 만족한 조건의 수를 출력하고, 4 개이면 '강함', 3 개이면 '보통', 그 밖에는 '약함' 을 출력합니다.
# ##     입력 예 1: Python2026
# ##     출력 예 1:
# ##         만족한 조건: 4
# ##         강함
# ##     입력 예 2: hello
# ##     출력 예 2:
# ##         만족한 조건: 1
# ##         약함
# ## ----------------------------------------------------------------

# Input only; write the solution below.
password = input("Password: ")

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
# 반복문 대신 문자 집합의 교집합으로 포함 여부를 검사한다.
digits = set('0123456789')
uppercase = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
lowercase = set('abcdefghijklmnopqrstuvwxyz')
characters = set(password)
conditions = (len(password) >= 8, bool(characters & digits),
              bool(characters & uppercase), bool(characters & lowercase))
count = sum(conditions)
print(f'만족한 조건: {count}')
print('강함' if count == 4 else '보통' if count == 3 else '약함')


# ## (4) 가위바위보 세 판
# ##     - A 가 낸 세 판과 B 가 낸 세 판을 한 줄씩 입력받습니다. (가위 / 바위 / 보, 공백 구분)
# ##     - A 와 B 가 각각 몇 판 이겼는지 'A 2승, B 1승' 형식으로 출력합니다.
# ##     - 더 많이 이긴 쪽을 'A 승리' 또는 'B 승리' 로, 같으면 '무승부' 로 출력합니다.
# ##     입력 예 1:
# ##         가위 바위 보
# ##         보 바위 가위
# ##     출력 예 1:
# ##         A 1승, B 1승
# ##         무승부
# ##     입력 예 2:
# ##         바위 바위 보
# ##         가위 가위 보
# ##     출력 예 2:
# ##         A 2승, B 0승
# ##         A 승리
# ## ----------------------------------------------------------------
win = {"가위": "보", "바위": "가위", "보": "바위"}

# Input only; write the solution below.
a_moves = input("A: three moves: ").split()
b_moves = input("B: three moves: ").split()

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
# 세 판이 고정되어 있어 판별 결과 세 개를 합산한다.
a_wins = sum((win[a_moves[0]] == b_moves[0], win[a_moves[1]] == b_moves[1], win[a_moves[2]] == b_moves[2]))
b_wins = sum((win[b_moves[0]] == a_moves[0], win[b_moves[1]] == a_moves[1], win[b_moves[2]] == a_moves[2]))
print(f'A {a_wins}승, B {b_wins}승')
if a_wins > b_wins:
    print(f'A 승리')
elif a_wins < b_wins:
    print(f'B 승리')
else:
    print(f'무승부')


# ## (5) 좌석 예매
# ##     - '행 열' 을 한 줄로 입력받습니다. (1 부터 세는 번호)
# ##     - seats 에 없는 자리이면 '없는 좌석', 'X' 인 자리이면 '이미 예약된 좌석' 을 출력합니다.
# ##     - 'O' 인 자리이면 'X' 로 바꾸고 '예약 완료' 를 출력합니다. 마지막에 남은 빈자리 수와 seats 를 출력합니다.
# ##     입력 예 1: 1 2
# ##     출력 예 1:
# ##         예약 완료
# ##         빈자리: 3
# ##         [['O', 'X', 'X'], ['X', 'O', 'O']]
# ##     입력 예 2: 2 1
# ##     출력 예 2:
# ##         이미 예약된 좌석
# ##         빈자리: 4
# ##         [['O', 'O', 'X'], ['X', 'O', 'O']]
# ## ----------------------------------------------------------------
seats = [["O", "O", "X"], ["X", "O", "O"]]

# Input only; write the solution below.
row, col = map(int, input("Row column: ").split())

# 풀이: 입력값을 처리하고 문제의 출력 형식에 맞춘다.
# 음수 인덱스로 잘못 접근하지 않도록 입력 범위를 먼저 검사한다.
if not 1 <= row <= len(seats):
    print(f'없는 좌석')
elif not 1 <= col <= len(seats[row - 1]):
    print(f'없는 좌석')
elif seats[row - 1][col - 1] == 'X':
    print(f'이미 예약된 좌석')
else:
    seats[row - 1][col - 1] = 'X'
    print(f'예약 완료')
# 주어진 좌석표는 두 행으로 고정되어 있다.
empty = seats[0].count('O') + seats[1].count('O')
print(f'빈자리: {empty}')
print(f'{seats}')

