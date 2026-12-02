# 본 수업 DAY07 — 클래스와 텍스트 파일

2026년 12월 1일 수업 실습을 정리했습니다.

[모듈과 패키지 학습 노트](modules/STUDY_NOTES.md)에서 import, 표준 라이브러리, 사용자 모듈 실습을 이어서 복습합니다.

## 학습 목표

클래스로 객체의 상태와 동작을 표현하고, 상속과 메서드 재정의를 연습합니다. 텍스트 파일에 데이터를 쓰고 다시 읽습니다.

## 강의자료와 실습 연결

| 자료 | 읽을 부분 | 해당 코드 |
| --- | --- | --- |
| 《PYTHON_DAY07_클래스_기초_이해》 | 객체 초기화, self, 상속, 오버라이딩, super | [클래스](ex_class01.py), [상속](ex_class02.py) |
| 《PYTHON_DAY017_파일입출력_인코딩》 | 파일 모드와 with, 줄 단위 읽기, UTF-8, 이스케이프 | [읽기·쓰기](ex_file01.py), [여러 줄 쓰기](ex_file02.py), [with](ex_file03.py), [이어쓰기](ex_file04.py), [이스케이프](ex_escape.py) |
| 《PYTHON_DAY07_예외처리》 | 변환 실패, 파일 없음, try와 except | [성적 파일 실습](../DAY06/STUDY_NOTES.md)의 첫 실행과 점수 입력 |

## 클래스 문제 — 인스턴스마다 다른 이름으로 동작하기

~~~python
class Dog:
    def __init__(self, name):
        self.name = name

    def eat(self, food):
        print(f'{self.name}의 먹이 {food}')

coco = Dog('코코')
leo = Dog('레오')
coco.eat('개껌')
leo.eat('사료')
~~~

~~~text
코코의 먹이 개껌
레오의 먹이 사료
~~~

`Dog`는 어떤 속성과 메서드를 사용할지 정의합니다. `Dog('코코')`로 만든 인스턴스의 `__init__()`은 `self.name`을 초기화합니다. `coco.eat('개껌')`에서 `self`는 `coco`이고 `food`에는 `'개껌'`이 전달됩니다. 레오의 메서드를 호출하면 레오의 이름을 읽습니다.

### 상속 문제 — 이름 초기화는 물려받고 먹는 동작을 바꾸기

~~~python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, '밥 먹는 중')


class Dog(Animal):
    def __init__(self, name, kind):
        super().__init__(name)
        self.kind = kind

    def eat(self):
        print(self.name, '간식과 사료 먹는 중')


pet = Dog('코코', '진돗개')
pet.eat()
print(pet.kind)
~~~

~~~text
코코 간식과 사료 먹는 중
진돗개
~~~

`super().__init__(name)`이 부모에 정의된 이름 초기화를 실행하고 자식은 품종을 추가합니다. `pet.eat()`은 자식이 재정의한 메서드를 호출합니다. [수업 코드](ex_class02.py)의 마지막 `Dog`는 부모의 `__init__()`을 그대로 물려받습니다. 위 예제는 품종을 추가한 복습 문제입니다.

## 파일 문제 — 쓴 기록이 언제 남는지 예상하기

| 모드 | 파일이 있을 때 | 파일이 없을 때 |
| --- | --- | --- |
| `rt` | 텍스트 읽기 | `FileNotFoundError` |
| `wt` | 열 때 기존 내용을 비우고 쓰기 | 생성 |
| `at` | 기존 내용 끝에 쓰기 | 생성 |
| `xt` | `FileExistsError` | 새 파일 생성 |

빈 연습 폴더에서 `wt`로 A를 쓰고 다시 `wt`로 B를 쓴 다음 `at`로 C를 붙입니다.

~~~python
with open('log.txt', 'wt', encoding='utf-8') as file:
    file.write('A\n')

with open('log.txt', 'wt', encoding='utf-8') as file:
    file.write('B\n')

with open('log.txt', 'at', encoding='utf-8') as file:
    file.write('C\n')

with open('log.txt', 'rt', encoding='utf-8') as file:
    lines = file.readlines()
print(len(lines), lines)
~~~

~~~text
2 ['B\n', 'C\n']
~~~

두 번째 `wt`에서 이전 기록을 비웁니다. `with` 블록을 벗어나면 파일이 닫힙니다. `write()`와 `writelines()`는 줄바꿈을 자동으로 넣지 않습니다. `read()`는 남은 내용을 한 문자열로, `readline()`은 다음 한 줄을, `readlines()`는 남은 줄 전체를 리스트로 반환합니다. 같은 파일 객체에서 처음부터 다시 읽으려면 `seek(0)`을 호출합니다. [파일 위치 예제](ex_file01.py)

### 인코딩과 구분자 확인

~~~python
line = '김 영희\t92\n'
print(repr(line))
print(len('한'), len('한'.encode('utf-8')))
name, score_text = line.rstrip('\n').split('\t')
print(name, int(score_text) + 3)
~~~

~~~text
'김 영희\t92\n'
1 3
김 영희 95
~~~

`repr()`로 화면에서 구분하기 어려운 탭과 줄바꿈을 볼 수 있습니다. `한`은 문자열 한 글자이고 UTF-8에서는 3바이트입니다. 쓰고 읽을 때 인코딩을 맞춰야 글자가 올바르게 복원됩니다. 텍스트에서 읽은 점수는 `int()`로 변환한 뒤 계산합니다. Windows 경로는 `Path`로 조합하거나 `r'C:\new\table.txt'`처럼 작성하면 경로의 `\n`과 `\t`가 이스케이프로 해석되는 것을 피할 수 있습니다.

## 예외 처리 문제 — 잘못된 점수와 유효한 0점 구분하기

~~~python
def parse_score(text):
    try:
        score = int(text)
    except ValueError:
        return None
    else:
        return score

print(parse_score('92'))
print(parse_score('구십이'))
print(parse_score('0'))
~~~

~~~text
92
None
0
~~~

`try`에는 실패할 수 있는 변환을 넣습니다. `except ValueError`는 변환 실패를 처리합니다. 호출하는 쪽은 `score is None`으로 실패를 확인하고 다시 입력받을 수 있습니다. `else`는 예외 없이 `try`가 끝났을 때 실행합니다. `finally`는 성공과 실패 모두에서 정리가 필요할 때 사용합니다. 파일을 닫을 때는 `with`를 적용할 수 있습니다.

성적 관리에서는 처음 실행해 파일이 없으면 `FileNotFoundError`를 처리해 빈 목록으로 시작합니다. 파일이 있는데 글자를 해석할 수 없는 상황은 인코딩 문제이며, 점수 필드가 정수가 아닌 상황은 변환 문제입니다.

### 파일 내용을 읽고 계산하기

- **텍스트 숫자 합계.** 10, 20, 30을 한 줄씩 저장한 파일을 `for line in file`로 읽습니다. `total += int(line)`으로 누적하면 `60`입니다. 빈 줄이 허용되는 데이터라면 변환 전에 `if not line.strip(): continue`로 건너뜁니다.
- **CSV 평균.** 제목 줄 뒤에 민수 90, 지수 75, 철수 82가 있는 CSV를 `csv.reader`로 읽습니다. `next(rows, None)`으로 제목을 건너뛰고 각 점수를 정수로 바꾸면 합계 247점, 3명, 평균 `82.3`입니다. 제목만 있는 입력은 평균을 계산하기 전에 인원수를 확인합니다.

<details>
<summary>복습 정답 — 김 영희가 두 칸으로 갈라진 원인은?</summary>

구분자 없이 `split()`을 호출하면 이름 속 공백도 기준이 됩니다. 학생 파일은 탭을 필드 구분자로 사용하므로 읽을 때 `split('\t')`을 지정합니다.

</details>
