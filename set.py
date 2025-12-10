def find_symmetric_difference(set1, set2):

    diff_method = set1.symmetric_difference(set2)

    diff_operator = set1 ^ set2

    return diff_method

set_A1 = {'red', 'green'}
set_A2 = {'blue', 'red'}
result_A = find_symmetric_difference(set_A1, set_A2)


set_B1 = {1, 2, 7, 4, 5}
set_B2 = {1, 5, 6, 7, 8, 9}
result_B = find_symmetric_difference(set_B1, set_B2)



print(f"Set 1 (A): {set_A1}")
print(f"Set 2 (A): {set_A2}")
print(f"Symmetric Difference (A): {result_A}")

print()

print(f"Set 1 (B): {set_B1}")
print(f"Set 2 (B): {set_B2}")
print(f"Symmetric Difference (B): {result_B}")
