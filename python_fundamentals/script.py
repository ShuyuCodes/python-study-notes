nums = [6, 4, 2, 1]
old_id = id(nums)

nums = nums[::-1]

print(old_id == id(nums))  # False

