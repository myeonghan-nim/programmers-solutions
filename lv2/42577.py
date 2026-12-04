def solution(phone_book):
    # 번호를 문자열로 정렬하면 어떤 번호 바로 뒤에는 그 번호로 시작하는 번호가 먼저 온다. 그래서 접두어 관계가 하나라도 있으면 이웃한 두 번호 사이에서 반드시 드러나므로, 이웃끼리만 비교하면 된다.
    # 시간 복잡도: O(N log N) (N은 번호 수, 번호 길이는 20 이하라 상수로 본다)
    numbers = sorted(phone_book)
    return not any(following.startswith(number) for number, following in zip(numbers, numbers[1:]))
