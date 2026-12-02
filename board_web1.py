"""import streamlit as st
 
SIZE = 3
st.title('버튼으로 판 그리기')
 
clicked = ''
for r in range(SIZE):
    cols = st.columns(SIZE)                    # 한 줄을 SIZE칸으로
    for c in range(SIZE):
        if cols[c].button(f'{r},{c}', key=f'{r}-{c}', use_container_width=True):
            clicked = f'{r}행 {c}열'            # 눌린 칸 기억
 
if clicked != '':
    st.info(f'{clicked}을 눌렀습니다.')
"""
import streamlit as st
for r in range(3):
    cols = st.columns(3)
    for c in range(3):
        cols[c].button(' ', key=f'{r}-{c}')
        # '0-0', '0-1', … '2-2' 모두 다르다
