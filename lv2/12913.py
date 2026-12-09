def solution(land):
    # best[c]는 지금까지 본 마지막 행에서 c열을 밟았을 때의 최고 점수다. 바로 윗행에서는 c열만 아니면 되므로, 윗행까지의 나머지 세 열의 최고 점수 가운데 가장 큰 값에 이번 칸의 점수를 더한다.
    # 시간 복잡도: O(N), N은 land의 행 수
    best = [0] * 4
    for row in land:
        best = [score + max(best[:c] + best[c + 1 :]) for c, score in enumerate(row)]
    return max(best)
