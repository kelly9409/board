bad = [['·'] * 3] * 3          # ✘ 같은 줄 하나를 3번 가리킨다
bad[0][0] = '●'
for row in bad:
    print(' '.join(row))
 
print()
 
good = []
for r in range(3):
    good.append(['·'] * 3)     # ✔ 줄마다 새 리스트
print(good)                  # 리스트 모양 그대로
good[0][0] = '●'
for row in good:
    print(' '.join(row))
