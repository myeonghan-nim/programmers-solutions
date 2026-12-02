def solution(fees, records):
    # 기록을 시간순으로 읽으며 입차 시각을 기억해 두었다가 출차할 때 머문 시간을 차량별로 더한다. 끝까지 출차하지 않은 차량은 23:59에 나간 것으로 계산한 뒤, 누적 시간으로 요금을 한 번에 정산한다.
    # 시간 복잡도: O(n + m log m) (n은 기록의 수, m은 차량의 수)
    base_time, base_fee, unit_time, unit_fee = fees

    entered_at = {}  # 지금 주차장 안에 있는 차량만 담긴다
    parked_minutes = {}
    for record in records:
        clock, car, kind = record.split()
        minute = int(clock[:2]) * 60 + int(clock[3:])
        if kind == "IN":
            entered_at[car] = minute
        else:
            parked_minutes[car] = parked_minutes.get(car, 0) + minute - entered_at.pop(car)
    for car, minute in entered_at.items():
        parked_minutes[car] = parked_minutes.get(car, 0) + 23 * 60 + 59 - minute

    answer = []
    for car in sorted(parked_minutes):  # 차량 번호는 모두 네 자리 문자열이라 문자열 정렬이 곧 번호순이다
        extra = max(0, parked_minutes[car] - base_time)
        units = (extra + unit_time - 1) // unit_time  # 나누어떨어지지 않으면 올림
        answer.append(base_fee + units * unit_fee)
    return answer
