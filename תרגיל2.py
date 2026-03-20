
def safe_code(code: list) -> bool:
    while True:
        print('Enter the secret code: ')
        for i in range(len(code)):
            x = int(input('X : '))
            if x == code[i]:
                print('Correct')
            else:
                print('Wrong. try again from thr start')
                break
        if x == code[-1]:
            print('You succeeded!')
            return True

print(safe_code([1, 2, 3, 10, 20, 30]))

# another way :

def safe_code2(code: list) -> bool:
    i = 0
    while i < len(code):
        if i == 0:
            print('Enter the secret code: ')
        x = int(input('X : '))
        if x == code[i]:
            print('Correct')
            i += 1
        else:
            print('Wrong. try again from thr start')
            i = 0
            continue
        if i == len(code):
            print('You succeeded!')
            return True

print(safe_code2([1, 2, 3, 10, 20, 30]))
