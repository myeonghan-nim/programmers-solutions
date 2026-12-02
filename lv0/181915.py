def solution(my_string, index_list):
    # index_list의 순서가 곧 결과 글자의 순서이고, 같은 인덱스가 여러 번 나오면 그때마다 글자를 뽑는다
    return "".join(my_string[i] for i in index_list)
