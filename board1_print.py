SIZE = 3
 
board = []
for r in range(SIZE):
    row = []
    for c in range(SIZE):
        row.append('·')       # 빈 칸
    board.append(row)
 
print(board)                  # 리스트 모양 그대로
 
board[0][2] = '●'             # 0행 2열   ‘ㅁ’ + 한자버튼 선택
board[2][0] = '○'             # 2행 0열
 
print('   0 1 2')             # 열 번호
for r in range(SIZE):
    print(f"{r}  {' '.join(board[r])}")    # 행 번호 + 공백 2칸 + 한 줄

print(board)                  # 리스트 모양 그대로