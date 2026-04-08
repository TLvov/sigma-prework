def main():
    print(max_min([2, 4, 1, 0, 2, -1]))
    print(max_min([20, 50, 12, 6, 14]))
    print(max_min([100, -100]))


def max_min(numbers):
    max_num = numbers[0]
    min_num = numbers[0]
    for number in numbers:
        if number > max_num:
            max_num = number
        if number < min_num:
            min_num = number
    return min_num, max_num


if __name__ == "__main__":
    main()
