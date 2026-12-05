def solution(n, tops):
    # 왼쪽부터 (위로 뾰족한 삼각형, 아래로 뾰족한 삼각형) 한 쌍씩 채워 나간다. 아래로 뾰족한 삼각형을 오른쪽 삼각형과 마름모로 묶었는지에 따라 다음 쌍의 선택지가 달라지므로 두 경우를 나눠 센다.
    # 시간 복잡도: O(n)
    tied_right, others = 0, 1
    for top in tops:
        # 앞 쌍이 오른쪽으로 묶였으면 이번 쌍의 왼쪽 삼각형이 이미 덮여 선택지가 하나 줄고, 위에 삼각형이 붙어 있으면 위쪽 마름모라는 선택지가 하나 는다.
        tied_right, others = (tied_right + others) % 10007, (tied_right * (1 + top) + others * (2 + top)) % 10007
    return (tied_right + others) % 10007
