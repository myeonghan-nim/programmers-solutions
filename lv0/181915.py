def solution(my_string, index_list):
    # index_list의 순서가 곧 결과 글자의 순서이고, 같은 인덱스가 여러 번 나오면 그때마다 글자를 뽑는다
    # 시간 복잡도: O(m), m은 index_list의 길이
    return "".join(my_string[i] for i in index_list)
