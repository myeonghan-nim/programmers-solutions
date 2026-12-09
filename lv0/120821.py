def solution(num_list):
    # reverse()는 원본을 제자리에서 바꾸고 None을 돌려주므로, 뒤집힌 새 리스트가 필요할 때는 [::-1] 슬라이스를 쓴다
    # 시간 복잡도: O(n), n은 num_list의 길이
    return num_list[::-1]
