# 120830 · 양꼬치
# https://school.programmers.co.kr/learn/courses/30/lessons/120830


def solution(n, k):
    free = n // 10
    answer = n * 12000 + (k - free) * 2000
    return answer


# 확인할 때: 괄호 안에 문제의 예제 값을 넣고 아래 줄의 맨 앞 #을 지운다
# print(solution())
