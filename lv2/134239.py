def solution(k, ranges):
    # 꺾은선 그래프의 한 칸(x부터 x + 1까지)은 사다리꼴이라 넓이가 (왼쪽 높이 + 오른쪽 높이) / 2다. 이 넓이를 앞에서부터 누적해 두면 어떤 구간의 정적분이든 누적값 두 개의 차로 바로 구할 수 있다.
    # 시간 복잡도: O(n + m) (n은 우박수열이 1이 될 때까지의 횟수, m은 구간의 수)
    areas = [0.0]  # areas[x]는 0부터 x까지의 넓이
    height = k
    while height > 1:
        next_height = height // 2 if height % 2 == 0 else height * 3 + 1
        areas.append(areas[-1] + (height + next_height) / 2)
        height = next_height

    n = len(areas) - 1
    answer = []
    for start, offset in ranges:
        end = n + offset
        # 끝점은 n 이하이고 시작점은 0 이상이므로, start <= end이기만 하면 두 인덱스 모두 범위 안에 있다
        answer.append(areas[end] - areas[start] if start <= end else -1.0)
    return answer
