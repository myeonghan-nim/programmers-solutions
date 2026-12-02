def solution(picture, k):
    # 가로와 세로를 모두 k배 해야 하므로 글자를 k번 늘린 줄을 다시 k번 반복해 담는다
    return ["".join(c * k for c in row) for row in picture for _ in range(k)]
