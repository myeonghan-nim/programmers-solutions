def solution(queue1, queue2):
    # 두 큐를 이어 붙여 원형으로 보면 queue1은 언제나 그 위의 연속 구간 [left, right)이다. queue1에서 꺼내면 left가, queue2에서 꺼내 queue1에 넣으면 right가 한 칸 나아간다.
    # 원소가 모두 양수라서 queue1의 합이 목표보다 크면 left를, 작으면 right를 옮기는 것 말고는 목표에 가까워질 방법이 없다. (투 포인터)
    # 시간 복잡도: O(n)
    numbers = queue1 + queue2
    size = len(numbers)
    total = sum(numbers)
    if total % 2:
        return -1
    target = total // 2

    left, right = 0, len(queue1)
    queue1_sum = sum(queue1)
    while left < size:  # left가 한 바퀴를 다 돌았다면 가능한 구간 시작점을 모두 확인한 것이다
        if queue1_sum == target:
            return left + right - len(queue1)
        if queue1_sum > target:
            queue1_sum -= numbers[left]
            left += 1
        else:
            queue1_sum += numbers[right % size]  # queue2로 넘어갔던 queue1의 원소가 되돌아오는 경우가 있어 원형으로 읽는다
            right += 1
    return -1
