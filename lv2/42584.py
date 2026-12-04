def solution(prices):
    # 스택에 '아직 가격이 떨어진 적 없는 시점'을 쌓아 둔다. 새 가격이 스택 맨 위 시점의 가격보다 낮으면 그 시점은 지금 처음 떨어진 것이므로 꺼내면서 버틴 시간(지금 - 그 시점)을 기록한다.
    # 스택에 남은 시점들의 가격은 아래에서 위로 갈수록 같거나 커지므로, 맨 위가 떨어지지 않았다면 그 아래도 떨어지지 않았다. 그래서 맨 위부터만 확인하면 된다.
    # 시간 복잡도: O(len(prices)) (각 시점은 스택에 한 번 들어가고 한 번 나온다)
    last = len(prices) - 1
    answer = [last - second for second in range(len(prices))]  # 끝까지 떨어지지 않는 경우의 값
    not_dropped = []
    for second, price in enumerate(prices):
        while not_dropped and prices[not_dropped[-1]] > price:
            past = not_dropped.pop()
            answer[past] = second - past
        not_dropped.append(second)
    return answer
