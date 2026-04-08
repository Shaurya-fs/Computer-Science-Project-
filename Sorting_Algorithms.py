import random
import time
import tracemalloc
from datetime import datetime, timedelta
import matplotlib.py

def bubble_sort(arr):
    result=arr.copy()
    n= len(result)

    for i in range(n):
        swapped = False
        for j in range(n-i-1):
                if result[j] > result[j+1]:
                     result[j] ,result[j+1]= result[j+1], result[j];
                     swapped=True
        if not swapped:
            break
        return result

def merge_sort(arr):
    if len(arr)<=1:
        return arr.copy()
    mid=len(arr)//2
    left_half=merge_sort(arr[:mid])
    right_half=merge_sort(arr[mid:])

    return merge(left_half,right_half)

def merge(left ,right):
    merged=[]
    i=0
    j=0
    while i< len(left) and j< len(right):
        if left[i]<=right[j]:
            merged.append(left[i])
            i+=1

        else:
            merged.append(right[j])
            j+=1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
def quick_sort(arr):
    if len(arr)<=1:
        return arr.copy()
    pivot=arr[len(arr)//2]
    left=[x for x in arr if x<pivot] #smaller  elements
    middle = [x for x in arr if x ==pivot]
    left = [x for x in arr if x > pivot]#bigger elements
    return quick_sort(left)+middle + quick_sort(right)

def generat_random_data(size):
    return [random.randint(1,20000)
            for _ in range(size)]
def generate_sorted_data(size):
    return list(range(size))
def generate_reverse_data(size):
    return list(range(size,0,-1))
def generate_nearly_sorted_data(size):
    data=list(range(size))
    swaps=max(1,size//10)
    for _ in range (swaps):
        i=random.randint(0,size-1)
        j=random.randint(0,size-1)
        data[i],data[j]=data[j],data[i]

    return data

def timestamp_data(size):
    base_timestamp=datetime(2026,4,7,0,0)
    return[
        (base_timestamp+ timedelta(minutes=random.randint(0,20000))).strftime("%Y%m%d%H%M")
        for _ in range(size)
    ]
def is_sorted(arr):
    return arr==sorted(arr)
def measure_algorithm(sort_function,data):
    data_copy=data.copy()
    tracemalloc.start()
    start_time=time.perf_counter()
    sorted_data=sort_function(data_copy)
    end_time=time.perf_counter()
    current_memory, peak_memory =tracemalloc.get_traced_memory()
    tracemalloc.stop()
    if not is_sorted(sorted_data):
        raise ValueError(f"{sort_function._name_}did not sort the data correctly.")
    execution_time= end_time - start_time
    return execution_time,peak_memory




