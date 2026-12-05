from itertools import accumulate


def solution(arr, left, right):
    # brr는 최대 10^10칸이라 직접 만들지 않는다. 길이가 같은 창을 한 칸 밀면 합은 (새로 들어오는 값 - 빠지는 값)만큼 변하고, 이 변화량은 창의 양 끝이 각자 같은 값 덩어리 안에 머무는 동안 일정하다.
    # 그래서 변화량이 일정한 구간마다 합이 K가 되는 시작 위치의 수를 식으로 센다. 구간은 덩어리 경계에서만 바뀌므로 2N개를 넘지 않는다.
    # 시간 복잡도: O(N)
    ends = list(accumulate(arr))  # ends[i]는 arr[i]로 채운 덩어리의 마지막 위치 (1부터 센다)
    length = right - left + 1

    def prefix_sum(count):
        return sum(value * min(max(count - (end - value), 0), value) for value, end in zip(arr, ends))

    k = prefix_sum(right) - prefix_sum(left - 1)

    matches = 0
    start, window_sum = 1, prefix_sum(length)
    last_start = ends[-1] - length + 1
    leaving = entering = 0  # 창에서 빠지는 칸(start)과 새로 들어오는 칸(start + length)이 속한 덩어리
    while start < last_start:
        while ends[leaving] < start:
            leaving += 1
        while ends[entering] < start + length:
            entering += 1
        steps = min(ends[leaving] - start, ends[entering] - (start + length)) + 1
        change = arr[entering] - arr[leaving]
        if change == 0:
            matches += steps * (window_sum == k)
        elif (k - window_sum) % change == 0 and 0 <= (k - window_sum) // change < steps:
            matches += 1
        start += steps
        window_sum += steps * change
    return [k, matches + (window_sum == k)]
