def subset_sum(nums, target, path=[]):
    if target == 0:
        print(path)
        return
    for i in range(len(nums)):
        if nums[i] <= target:
            subset_sum(nums[i+1:], target - nums[i], path + [nums[i]])

arr = [2, 4, 6, 10]
target = 16

print("Subsets:")
subset_sum(arr, target)