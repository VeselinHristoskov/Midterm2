

# List - mutable
my_list = [1, 2, 3]
my_list[0] = 99
print(my_list)  # [99, 2, 3] - works fine

# String - immutable
my_string = "hello"
my_string[0] = "H"  # TypeError! Can't change a character

def longest_al(filename):
    file = open(filename, "r")
    text = file.read()
    file.close()

    words = text.split()
    longest = ""

    for word in words:
        if word.endswith("al") and len(word) > len(longest):
            longest = word

    return longest

import random
random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))

for i in range(len(random_numbers)):
    if random_numbers[i] > 80:
        random_numbers[i] = -random_numbers[i]
    elif random_numbers[i] < 40:
        number = random_numbers[i]
        digit_sum = 0
        while number > 0:
            digit_sum += number % 10  # get the last digit
            number = number // 10     # remove the last digit
        random_numbers[i] = digit_sum

print(random_numbers)

def is_valid_url(url):
    # Here we check if it starts with http:// or https://
    if url.startswith("https://"):
        rest = url[8:]
    elif url.startswith("http://"):
        rest = url[7:]
    else:
        return False

    # There must be something after the scheme
    if len(rest) == 0:
        return False

    # Separate domain from the path
    if "/" in rest:
        domain = rest[:rest.index("/")]
    else:
        domain = rest

    # Domain can't be empty
    if len(domain) == 0:
        return False

    # Domain must have at least one dot (e.g. google.com)
    if "." not in domain:
        return False

    # Parts between dots can't be empty (no ".." or ending with ".")
    parts = domain.split(".")
    for part in parts:
        if len(part) == 0:
            return False

    return True