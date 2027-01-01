# 340200 · [PCCE 기출문제] 8번 / 닉네임 규칙
# https://school.programmers.co.kr/learn/courses/30/lessons/340200

def solution(nickname):
    answer = ""
    for letter in nickname:
        if letter == "l":
            answer += "I"
        elif letter == "w":
            answer += "vv"
        elif letter == "W":
            answer += "VV"
        elif letter == "O":
            answer += "0"
        else:
            answer += letter
    if len(answer) < 3:
        answer += "o"
    if len(answer) > 8:
        answer = answer[:8]
    return answer


# 확인할 때: 괄호 안에 문제의 예제 값을 넣고 아래 줄의 맨 앞 #을 지운다
# print(solution())
