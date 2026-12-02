def solution(storey):
    # 일의 자리부터 한 자리씩 0으로 만든다. 그 자리 숫자가 d면 내려가는 데 d번, 올라가는 데 10 - d번이 들고, 올라가면 윗자리에 1이 더해진다. 그래서 5보다 작으면 내려가고 크면 올라간다.
    # 딱 5일 때는 두 쪽 횟수가 같으므로 윗자리에 더해지는 1이 이득인 경우, 곧 윗자리 숫자가 5 이상이라 어차피 올라갈 때만 올라간다.
    # 시간 복잡도: O(log storey) (자릿수만큼 반복)
    remaining = storey
    stones = 0
    while remaining:
        remaining, digit = divmod(remaining, 10)
        if digit > 5 or (digit == 5 and remaining % 10 >= 5):
            stones += 10 - digit
            remaining += 1
        else:
            stones += digit
    return stones
