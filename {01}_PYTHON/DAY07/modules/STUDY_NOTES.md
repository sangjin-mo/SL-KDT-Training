# DAY07 모듈과 패키지

강의자료 《PYTHON_DAY07_모듈과패키지》의 import, 표준 라이브러리, 사용자 모듈, 패키지 설치를 실습 코드와 연결했습니다. 함수를 여러 파일에서 쓰게 되면 **어디에 정의했는지**, **어떤 이름으로 가져왔는지**, **가져올 때 어떤 코드가 실행되는지**를 구분해야 합니다.

## 1. 가져오는 세 가지 방법

| 작성 | 호출 | 읽는 방법 |
| --- | --- | --- |
| `import math` | `math.sqrt(49)` | math의 sqrt를 호출합니다. |
| `import math as m` | `m.sqrt(49)` | math를 m이라는 이름으로 씁니다. |
| `from math import sqrt` | `sqrt(49)` | sqrt를 지금 파일에서 바로 부릅니다. |

한 개의 Python 소스 파일을 모듈로 쓸 수 있습니다. 패키지는 관련 모듈을 묶어 `shop.price`처럼 점으로 접근할 수 있게 합니다. 일반적인 패키지 예제에는 `shop/__init__.py`와 `shop/price.py`가 있습니다. 표준 라이브러리에는 Python과 함께 제공되는 모듈들이 있고, pandas처럼 별도로 설치하는 외부 패키지도 있습니다.

[선택 가져오기 실습](ex_module_pkg01.py)의 `from math import factorial, pi`는 두 이름만 가져옵니다. [와일드카드 비교 예제](ex_module_pkg02.py)의 `from math import *`는 여러 이름을 한꺼번에 가져오므로 현재 파일에 정의한 이름과 겹칠 수 있습니다.

## 2. 표준 라이브러리를 실습에서 골라 쓰기

| 필요한 작업 | 모듈과 기능 | 코드 |
| --- | --- | --- |
| 원주율·팩토리얼 | `math.pi`, `math.factorial(4)` → `24` | [수학 함수](ex_module_pkg01.py) |
| 수치·항목 무작위 추출 | `random.random()`은 0 이상 1 미만, `randint(a, b)`는 양끝 포함, `choice()`는 한 항목을 고릅니다. `sample()`은 한 번 뽑을 때 같은 위치를 두 번 고르지 않습니다. | [무작위 추출](ex_module_pkg03.py) |
| 날짜와 시간 | `date`는 날짜, `datetime`은 날짜와 시간, 두 날짜의 차는 `timedelta`입니다. | [날짜·경로 예제](ex_module_pkg04.py) |
| 운영체제 경로 | `os.path.join()`은 환경에 맞는 구분자로 붙이고, `splitext()`는 확장자를 분리합니다. | [날짜·경로 예제](ex_module_pkg04.py) |

~~~python
from datetime import date

day = date(2026, 12, 2)
weekdays = "월화수목금토일"
print(weekdays[day.weekday()])  # 수
print((date(2026, 12, 25) - day).days)  # 23
~~~

`weekday()`가 월요일을 0으로 반환하므로 문자열 역시 월요일부터 적습니다. 경로 예제에서 상대 경로는 현재 작업 폴더를 기준으로 해석됩니다. `os.path.abspath()`는 그 기준에서 절대 경로를 만들고, `exists()`는 대상이 있는지 확인합니다. `makedirs(..., exist_ok=True)`는 필요한 상위 폴더까지 만들며, 만든 폴더가 이미 있어도 실행할 수 있습니다.

## 3. 내가 만든 모듈과 __name__

[ex_mymodule.py](ex_mymodule.py)에 `print_info()`를 정의하고, 같은 폴더의 [ex_test.py](ex_test.py)에서 `import ex_mymodule as my`와 `my.print_info()`를 사용합니다. 파일명은 확장자 없이 가져옵니다.

| 실행 방법 | ex_mymodule.py 내부의 `__name__` | 결과 |
| --- | --- | --- |
| `python ex_mymodule.py` | `'__main__'` | 조건 안의 자체 테스트가 실행됩니다. |
| `python ex_test.py` | `'ex_mymodule'` | 함수 정의를 가져옵니다. 이름과 전화번호는 `my.print_info()`에서 한 번 출력합니다. |

`import`는 처음 가져오는 모듈의 최상위 코드를 실행합니다. 그래서 테스트 출력은 `if __name__ == '__main__':` 안에 둡니다. `ex_test.py`에서 팩토리얼을 가져오는 수학 실습 모듈은 가져올 때 최상위 예제 출력도 보여 줍니다. 두 파일의 출력 차이를 직접 비교해 보세요.

### 가져오기 오류 읽기

| 오류 | 확인할 부분 |
| --- | --- |
| `ModuleNotFoundError` | `ex_module_pkg01.py`처럼 실제 파일 이름과 import의 철자가 같은지, 외부 패키지라면 실행 중인 인터프리터의 환경에 설치했는지 확인합니다. |
| `NameError: name 'print_info' is not defined` | `import ex_mymodule as my`로 가져왔다면 `my.print_info()`로 호출합니다. |
| 가져오자마자 같은 내용이 출력됨 | 모듈의 최상위에 테스트 호출이 있는지 확인합니다. |

### 설치와 가져오기

터미널에서 환경을 선택한 다음 `python -m pip show pandas`로 해당 인터프리터에 pandas가 있는지 확인할 수 있습니다. 설치가 필요한 환경에서는 `python -m pip install pandas`를 사용하고, Python 코드에서는 `import pandas as pd`로 가져옵니다. 이 폴더의 실습은 표준 라이브러리를 사용합니다.

## 4. 교안 실습 4문제 복습

| 문제 | 풀이에서 선택한 문법 | 기대 결과 |
| --- | --- | --- |
| 가져오기 세 방식 | `math.floor(3.7)`, 별명으로 `ceil(3.2)`, 직접 가져온 `sqrt(49)` | `3`, `4`, `7.0` |
| 두 날짜 비교 | `end.month`, `end.day`, `(end - start).days`, `start < end` | 12월 1일과 25일이라면 `12 25`, `24`, `True` |
| 사용자 모듈 호출 | `import util`로 `util.double(21)`, `from util import hello`로 `hello('민수')`, `import util as u`로 `u.double(5)` | `42`, 인사말, `10` |
| 이름으로 경로 구성 | `path = os.path.join(folder, name)` 후 `os.path.splitext(path)[1]` | `data`와 `score.csv`라면 Windows에서 `data\score.csv`와 `.csv` |

[DAY07 학습 노트](../STUDY_NOTES.md) · [파이썬 종합 학습 노트](../../STUDY_NOTES.md)
