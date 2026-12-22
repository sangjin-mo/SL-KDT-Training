"""UCI 공식 출처에서 원본 CSV를 받아 프로젝트 폴더에 준비한다."""

from pathlib import Path
import hashlib
import zipfile
import io
import urllib.request

PROJECT = Path(__file__).resolve().parent
NAME = 'PhiUSIIL_Phishing_URL_Dataset.csv'
EXPECTED_SHA256 = 'a236549cd369cd80bd478ff8e1779cbf44c58d5c3f79f7a51a1adbed7d06d1c6'
target = PROJECT / NAME
DATA_URL = 'https://archive.ics.uci.edu/static/public/967/phiusiil+phishing+url+dataset.zip'

if target.exists():
    with target.open('rb') as f:
        actual = hashlib.file_digest(f, 'sha256').hexdigest()
    if actual != EXPECTED_SHA256:
        raise ValueError('기존 CSV가 검증한 원본과 다릅니다. 덮어쓰지 않습니다.')
    print('원본 CSV 확인 완료:', target)
else:
    print('UCI 공식 데이터 다운로드:', DATA_URL)
    request = urllib.request.Request(DATA_URL, headers={'User-Agent': 'MiniProject03-DataSetup/1.0'})
    with urllib.request.urlopen(request, timeout=120) as response:
        archive = response.read()
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        # 지정한 CSV 하나만 읽으며 압축 파일 안의 경로를 그대로 추출하지 않는다.
        member = next((n for n in z.namelist() if Path(n).name == NAME), None)
        if member is None:
            raise ValueError('UCI 압축본에서 CSV를 찾을 수 없습니다.')
        payload = z.read(member)
    if hashlib.sha256(payload).hexdigest() != EXPECTED_SHA256:
        raise ValueError('압축본의 CSV 검증에 실패했습니다.')
    with target.open('xb') as f:
        f.write(payload)
    print('원본 CSV 준비 완료:', target)

print('분석 노트북을 위에서부터 실행하세요. 데이터셋의 사이트 URL에는 접속하지 않습니다.')
