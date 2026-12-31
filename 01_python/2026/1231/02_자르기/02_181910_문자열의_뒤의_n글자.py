# 181910 · 문자열의 뒤의 n글자
# https://school.programmers.co.kr/learn/courses/30/lessons/181910


def solution(my_string, n):
    answer = my_string[len(my_string) - n :]
    return answer


# 확인할 때: 괄호 안에 문제의 예제 값을 넣고 아래 줄의 맨 앞 #을 지운다
# print(solution())
