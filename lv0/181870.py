def solution(str_arr):
    # "ad"가 문자열 어디에 있든 빼야 하므로 시작이나 끝만 보지 않고 in으로 전체를 확인한다
    # 시간 복잡도: O(n), n은 str_arr의 전체 글자 수
    return [s for s in str_arr if 'ad' not in s]
