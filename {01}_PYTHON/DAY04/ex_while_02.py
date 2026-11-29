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