def bubble_sort(arr):
    """
    冒泡排序算法
    时间复杂度: O(n²)
    空间复杂度: O(1)
    """
    n = len(arr)
    
    # 外层循环控制排序轮数
    for i in range(n):
        # 内层循环进行相邻元素比较和交换
        # 每轮排序后，最大的元素会"冒泡"到末尾
        # 因此内层循环可以减少i次比较
        for j in range(0, n - i - 1):
            # 如果前一个元素大于后一个元素，则交换它们
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
        
        # 打印每轮排序后的状态（可选）
        print(f"第 {i + 1} 轮排序后: {arr}")
    
    return arr


def bubble_sort_optimized(arr):
    """
    优化版冒泡排序算法
    如果某一轮没有发生交换，说明数组已经有序，可以提前退出
    """
    n = len(arr)
    
    for i in range(n):
        # 标记本轮是否发生交换
        swapped = False
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        print(f"第 {i + 1} 轮排序后: {arr}")
        
        # 如果没有发生交换，说明数组已经有序，可以提前退出
        if not swapped:
            print(f"数组在第 {i + 1} 轮后已经有序，提前退出")
            break
    
    return arr


def main():
    """主函数，演示冒泡排序的使用"""
    
    # 测试用例1：普通数组
    print("=== 测试用例1：普通数组 ===")
    arr1 = [64, 34, 25, 12, 22, 11, 90]
    print(f"原始数组: {arr1}")
    sorted_arr1 = bubble_sort(arr1.copy())
    print(f"排序后数组: {sorted_arr1}")
    print()
    
    # 测试用例2：已排序数组
    print("=== 测试用例2：已排序数组 ===")
    arr2 = [1, 2, 3, 4, 5]
    print(f"原始数组: {arr2}")
    sorted_arr2 = bubble_sort_optimized(arr2.copy())
    print(f"排序后数组: {sorted_arr2}")
    print()
    
    # 测试用例3：逆序数组
    print("=== 测试用例3：逆序数组 ===")
    arr3 = [5, 4, 3, 2, 1]
    print(f"原始数组: {arr3}")
    sorted_arr3 = bubble_sort(arr3.copy())
    print(f"排序后数组: {sorted_arr3}")
    print()
    
    # 测试用例4：包含重复元素的数组
    print("=== 测试用例4：包含重复元素的数组 ===")
    arr4 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    print(f"原始数组: {arr4}")
    sorted_arr4 = bubble_sort(arr4.copy())
    print(f"排序后数组: {sorted_arr4}")
    print()
    
    # 测试用例5：空数组
    print("=== 测试用例5：空数组 ===")
    arr5 = []
    print(f"原始数组: {arr5}")
    sorted_arr5 = bubble_sort(arr5.copy())
    print(f"排序后数组: {sorted_arr5}")
    print()
    
    # 测试用例6：单元素数组
    print("=== 测试用例6：单元素数组 ===")
    arr6 = [42]
    print(f"原始数组: {arr6}")
    sorted_arr6 = bubble_sort(arr6.copy())
    print(f"排序后数组: {sorted_arr6}")


if __name__ == "__main__":
    main()
