def solution(lines):
    # 요청 [s, e]가 구간 [x, x + 999]와 겹치려면 x가 [s - 999, e] 안에 있어야 하므로, 이 구간들이 가장 많이 겹치는 개수를 스위핑으로 구한다.
    # 시간 복잡도: O(N log N)
    events = []
    for line in lines:
        _, clock, duration = line.split()
        h, m, sec = clock.split(":")
        end = (int(h) * 3600 + int(m) * 60) * 1000 + round(float(sec) * 1000)
        start = end - round(float(duration[:-1]) * 1000) + 1
        events.append((start - 999, 1))
        events.append((end + 1, -1))

    # 같은 시각이면 끝나는 사건(-1)이 먼저 처리되도록 정렬한다.
    events.sort()
    answer = count = 0
    for _, delta in events:
        count += delta
        answer = max(answer, count)
    return answer
