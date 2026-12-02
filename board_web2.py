import streamlit as st
 
SIZE = 3
 
if 'board' not in st.session_state:          # 처음 한 번만 빈 판 만들기
    board = []
    for r in range(SIZE):
        board.append([' '] * SIZE)           # 빈 칸 = 전각 공백
    st.session_state.board = board
    st.session_state.stone = '●'
 
st.title('돌 놓기 연습')
st.write('지금 차례 :', st.session_state.stone)

board = st.session_state.board
for r in range(SIZE):
    cols = st.columns(SIZE)
    for c in range(SIZE):
        if cols[c].button(board[r][c], key=f'{r}-{c}', use_container_width=True):
            if board[r][c] == ' ':                       # 빈 칸일 때만
                board[r][c] = st.session_state.stone
                if st.session_state.stone == '●':         # 차례 바꾸기
                    st.session_state.stone = '○'
                else:
                    st.session_state.stone = '●'
                st.rerun()
 
if st.button('판 지우기'):
    del st.session_state.board
    st.rerun()