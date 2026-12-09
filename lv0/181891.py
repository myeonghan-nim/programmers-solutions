def solution(num_list, n):
    # n번째 원소(인덱스 n - 1)까지가 앞부분이므로 경계는 인덱스 n이고, [n:]과 [:n]은 겹치거나 빠지는 원소 없이 리스트를 둘로 나눈다
    # 시간 복잡도: O(m), m은 num_list의 길이
    return num_list[n:] + num_list[:n]
