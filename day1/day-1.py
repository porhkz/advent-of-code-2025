def calculate(curr, number, rotation):
    dial = 100
    mod = number % dial
    
    if rotation == "L":
        result = (curr - mod ) % dial

    if rotation == "R":
        result = (curr + mod) % dial
    return result

if __name__ == '__main__':
    with open('day1_inputs.txt') as file:
        count = 0
        curr = 50

        for line in file:
            curr = calculate(curr, int(line[1:len(line)]), line[0:1])

            if curr == 0:
                count += 1
    
        print(count)