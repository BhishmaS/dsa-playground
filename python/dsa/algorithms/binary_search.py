def find_min(nums: list[int]) -> int:
    """Minimum of a rotated sorted array (same idea as C# BinarySearch.FindMin)."""
    start, end = 0, len(nums) - 1
    while start < end:
        mid = start + (end - start) // 2
        if nums[mid] > nums[end]:
            start = mid + 1
        else:
            end = mid
    return nums[start]
