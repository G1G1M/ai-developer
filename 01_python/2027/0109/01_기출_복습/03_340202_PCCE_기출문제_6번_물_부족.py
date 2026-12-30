# 340202 · [PCCE 기출문제] 6번 / 물 부족
# https://school.programmers.co.kr/learn/courses/30/lessons/340202

def solution(storage, usage, change):
    total_usage = 0
    for i in range(len(change)):
        usage = total_usage * change[i]/100
        total_usage += usage
        if total_usage > storage:
            return i
    
    return -1


# 확인할 때: 괄호 안에 문제의 예제 값을 넣고 아래 줄의 맨 앞 #을 지운다
# print(solution())
