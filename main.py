test_dict = {
    'a': 3,
    'b': 2,
    'c': 3,
    'd': 4,
    'e': 3
}

def check_value_frequency(dictionary, target_value):
    frequency = list(dictionary.values()).count(target_value)
    return frequency

value_to_check = 3
result = check_value_frequency(test_dict, value_to_check)
print(f"The value {value_to_check} appears {result} times in the dictionary.")