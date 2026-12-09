def solution(todo_list, finished):
    # 두 리스트의 같은 인덱스가 한 쌍이므로 zip으로 묶으면 인덱스를 직접 다루지 않아도 된다
    # 시간 복잡도: O(n), n은 todo_list의 길이
    return [todo for todo, done in zip(todo_list, finished) if not done]
