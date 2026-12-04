MESSAGE_ENDING = {"Enter": "님이 들어왔습니다.", "Leave": "님이 나갔습니다."}


def solution(record):
    # 닉네임은 나중에 바뀔 수 있으므로 메시지를 바로 만들지 않는다. 기록을 훑으며 '누가(유저 아이디) 무엇을 했는지'만 순서대로 적어 두고 아이디별 마지막 닉네임을 갱신한 뒤, 끝에서 그 닉네임으로 메시지를 만든다.
    # 시간 복잡도: O(len(record))
    nickname_of = {}
    events = []
    for line in record:
        action, user_id, *nickname = line.split()
        # 닉네임은 Enter와 Change에만 붙어 있다.
        if nickname:
            nickname_of[user_id] = nickname[0]
        if action != "Change":
            events.append((user_id, action))
    return [nickname_of[user_id] + MESSAGE_ENDING[action] for user_id, action in events]
