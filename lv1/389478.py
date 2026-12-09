def solution(n, w, num):
    # num이 있는 열에서 num 위로 쌓인 층 수를 세면 꺼내야 하는 개수다. 맨 위층만 덜 찼을 수 있어, 그 층의 마지막 상자가 num의 열까지 왔는지만 따로 본다
    # 시간 복잡도: O(1)
    def column(box):  # 0부터 센 상자 번호의 열. 홀수 층은 오른쪽에서 왼쪽으로 놓는다
        return w - 1 - box % w if box // w % 2 else box % w

    floor, last_floor = (num - 1) // w, (n - 1) // w
    col, last_col = column(num - 1), column(n - 1)
    reached = col >= last_col if last_floor % 2 else col <= last_col
    return last_floor - floor + reached
