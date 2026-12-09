def solution(my_string, is_suffix):
    # 접미사는 문자열 맨 끝에 맞닿아 있어야 하므로 in이 아닌 endswith로 확인한다. is_suffix가 더 길면 저절로 False다
    # 시간 복잡도: O(m), m은 is_suffix의 길이
    return int(my_string.endswith(is_suffix))
