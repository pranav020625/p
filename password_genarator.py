T = int(input().strip())

for _ in range(T):
    num, name = input().strip().split()

    try:
        num_str = str(num)
        if '.' in num_str:
            integer_part, decimal_part = num_str.split('.')
            num_str = integer_part + decimal_part
        else:
            num_str += '0'

        exp = len(num_str) - 1
        coefficient = int(num_str) / (10 ** exp)

        scientific_notation_str = f"{coefficient:.1f}e{exp}"
        coefficient_str, exp_str = scientific_notation_str.split('e')
        coefficient_str = ''.join([word[:3] for word in map(str, map(int, coefficient_str.split('.')))])
        exp_str = str(sum(map(int, exp_str)))[-1]

        S1 = coefficient_str + "-e+" + exp_str
        odd = int(exp_str) % 2
        S2 = ""
        for i, char in enumerate(name, start=1):
            if i % 2 == odd:
                S2 += char.lower()

        password = f"{S1}@{S2}"

    except ValueError:
        password = "Invalid input"

    print(password)
