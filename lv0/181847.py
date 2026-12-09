def solution(n_str):
    # 왼쪽의 0만 떼야 하므로 양쪽을 다 떼는 strip이나 모든 0을 지우는 replace가 아니라 lstrip을 쓴다. 가운데와 끝의 0은 그대로 남는다
    # 시간 복잡도: O(n), n은 n_str의 길이
    return n_str.lstrip("0")
