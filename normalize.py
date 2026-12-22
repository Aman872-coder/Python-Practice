def normalize(nums):
    minimum = min(nums)
    maximum = max(nums)

    if maximum == minimum:
        return [0 for x in nums]

    return [(x - minimum) / (maximum - minimum) for x in nums]


numbers = [10, 20, 30, 40, 50]
print(normalize(numbers))