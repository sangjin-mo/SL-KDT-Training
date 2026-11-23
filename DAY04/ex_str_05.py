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