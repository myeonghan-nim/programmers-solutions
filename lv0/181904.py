def solution(my_string, m, c):
    # 한 줄에 m글자씩 적으면 c번째 열의 글자는 인덱스 c-1부터 m 간격으로 나온다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string[c - 1 :: m]
