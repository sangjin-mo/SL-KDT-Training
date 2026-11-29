## ------------------------------------------------------------------
## comprehension
## - list / tuple / dict / set + comprehension
## - list / tuple / dict / set + for + 조건부표현식
## - [for ~ in     if]
## ------------------------------------------------------------------
## [[1,2,3],[4,5,6],[7,8,9]] 2d -> 1d [1,2,3,4,5,6,7,8,9]
## ------------------------------------------------------------------

## ------------------------------------------------------------------
dimTwo = [[1,2,3],[4,5,6],[7,8,9]]

## 2d -> 1d
dimOne = []

for row in dimTwo:      ## List
#    print(row)
    for num in row:     ## 원소
#        print(num)
        dimOne.append(num)
print(f'2D -> 1D: {dimOne}')    
## ------------------------------------------------------------------
dimOne2 = [ num for row in dimTwo    for num in row ]  
#                     --(1)--
#                                        --(2)-- 
#             --(3)--                                  
print(f'2D -> 1D: {dimOne2}')  


## -----------------------------------------------------------------
## 2 ~ 9단 Listcomperhension
dan = [2,3,4,5,6,7,8,9]
num = [1,2,3,4,5,6,7,8,9]
result = [line for d in dan for line in [f'---{d}단---'] + [f'{d} x {n} = {d * n}' for n in num]]

for gugu in result:
    print(f'{gugu}')



    