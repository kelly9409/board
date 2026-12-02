import random
import streamlit as st
 
st.title('로또 번호 직접 고르기')
 
if 'picked' not in st.session_state:      # 처음 한 번만
    st.session_state.picked = []          # 고른 번호 목록
    st.session_state.msg = ''             # 안내 문구
 
def toggle(n):                            # 번호 버튼을 누르면
    picked = st.session_state.picked
    st.session_state.msg = ''
    if n in picked:
        picked.remove(n)                  # 있으면 빼고
    elif len(picked) < 6:
        picked.append(n)                  # 없으면 넣고
    else:
        st.session_state.msg = '번호는 6개까지만 고를 수 있어요'
def reset():
    st.session_state.picked = []
    st.session_state.msg = ''
 
def auto_fill():                          # 남은 자리만 자동으로
    picked = st.session_state.picked
    rest = []
    for n in range(1, 46):
        if n not in picked:
            rest.append(n)
    picked += random.sample(rest, 6 - len(picked))
    st.session_state.msg = ''
for r in range(7):                        # 7줄
    cols = st.columns(7)                  # 한 줄에 7칸
    for c in range(7):
        n = r * 7 + c + 1                 # (줄, 칸) → 번호
        if n > 45:
            break
        kind = 'secondary'                # 흰 버튼
        if n in st.session_state.picked:
            kind = 'primary'              # 고른 번호는 빨간 버튼
        cols[c].button(str(n), key=f'n{n}', type=kind, on_click=toggle,
                       args=(n,), use_container_width=True)

c1, c2 = st.columns(2)
c1.button('초기화', on_click=reset, use_container_width=True)
c2.button('자동선택', on_click=auto_fill, use_container_width=True)
 
if st.session_state.msg:
    st.warning(st.session_state.msg)
words = []
for n in sorted(st.session_state.picked):
    words.append(str(n))
st.write(f'고른 번호 ({len(words)}/6) :', ', '.join(words))