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