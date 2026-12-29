while True:
    s = input()

    if s == '.':
        break

    stack = []
    flag = True

    for i in s:
        if i in ['[', '(']:
            stack.append(i)

        elif i in [')', ']']:
            if i == ')' and (stack and stack[-1] == '('):
                stack.pop()
            elif i == ']' and (stack and stack[-1] == '['):
                stack.pop()
            else:
                flag = False
                break

    if stack or not flag:
        print('no')
    else:
        print('yes')
