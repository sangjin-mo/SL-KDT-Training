# -------------------------------------------------------------
# 순서있는 자료형 Sequence Type Casting (형변환)
# - list() <=> tuple()
# - list() <=> str()
# - str() <=> tuple()
# -------------------------------------------------------------
msg = "Christmas"
lmsg = list(msg)
tmsg = tuple(msg)
print(f'msg => {msg},   lmsg => {lmsg},    tmsg => {tmsg}')

msg2= str(lmsg)
lmsg2 = list(msg2)
tmsg2 = tuple(msg2)
print(f'msg2 => {msg2},   lmsg2 => {lmsg2},    tmsg2 => {tmsg2}')