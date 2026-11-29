## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## 단어 5개 저장하는 리스트가 있는데 각 단어별 몇개의 원소를 가지는지 저장
## ------------------------------------------------------------------
wordList = ['good', 'christmas', 'kiwi', 'happy', 'new']
wordDict = {}
## for
for w in wordList:
    # key - word, value - number
    wordDict[w] = len(w)
print(wordList, wordDict, sep = '\n')
## ------------------------------------------------------------------
## 축약방식
wordDict2 = { w : len(w)  for w in wordList }
print(wordList, wordDict2, sep = '\n')
## ------------------------------------------------------------------
## 현재 dict의 key <=> value 상호 변경한 dict 만들기
## ------------------------------------------------------------------
## 변환전 : {'good': 4, 'christmas': 9, 'kiwi': 4, 'happy': 5, 'new': 3}
## 변환후 : {4: 'kiwi', 9: 'christmas', 5: 'happy', 3: 'new'}
## ------------------------------------------------------------------
## 일반 방식
## ------------------------------------------------------------------
print(f'변환전 : { wordDict}')

changeDict = {}

for k,v in wordDict.items():
    changeDict[v] = k
print(f'변환후 : { changeDict}')
## ------------------------------------------------------------------
## 축약방식
## ------------------------------------------------------------------
changeDict2 = { v:k for k ,v in wordDict.items() }
print(f'변환후 : { changeDict}')