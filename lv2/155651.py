def solution(book_time):
    # 필요한 객실 수는 동시에 쓰이는 객실이 가장 많은 순간의 개수와 같다. 입실 시각에 +1, 청소가 끝나는 시각(퇴실 + 10분)에 -1 하는 사건을 만들어 시간순으로 더해 가며 최댓값을 찾는다
    # 시간 복잡도: O(n log n)
    def to_minutes(clock):
        hours, minutes = map(int, clock.split(":"))
        return hours * 60 + minutes

    events = []
    for start, end in book_time:
        events.append((to_minutes(start), 1))
        events.append((to_minutes(end) + 10, -1))

    answer = rooms = 0
    # 같은 시각이면 튜플 비교에서 -1이 +1보다 앞서므로, 청소가 끝난 객실을 그 시각에 입실하는 손님이 바로 이어받는다
    for _, change in sorted(events):
        rooms += change
        answer = max(answer, rooms)
    return answer
