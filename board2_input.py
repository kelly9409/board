SIZE = 3
 
board = []
for r in range(SIZE):
    board.append(['·'] * SIZE)            # 한 줄씩 새로 만들기
 
 
def show(board):
    print('   0 1 2')
    for r in range(SIZE):
        print(f"{r}  {' '.join(board[r])}")
 
 
stone = '●'
placed = 0
show(board)

while placed < 4:                          # 돌 4개만 놓아 보기
    text = input(f'{stone} 차례 (행 열) : ').split()
    r = int(text[0])
    c = int(text[1])
    if not (0 <= r < SIZE and 0 <= c < SIZE):
        print('판 밖입니다. 0~2로 입력하세요.')
        continue
    if board[r][c] != '·':
        print('이미 돌이 있습니다.')
        continue
    board[r][c] = stone
    placed += 1
    show(board)
    if stone == '●':                       # 차례 바꾸기
        stone = '○'
    else:
        stone = '●'
