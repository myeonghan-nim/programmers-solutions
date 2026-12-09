def solution(num_list, n):
    # num_list의 길이가 n의 배수로 주어지므로 n개씩 끊으면 남는 조각 없이 2차원 리스트가 된다
    return [num_list[i : i + n] for i in range(0, len(num_list), n)]
