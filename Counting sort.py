import random

def counting_sort(arr):
    n = len(arr)
    Max = max(arr)
    
    count_arr = [0] * (Max + 1)
    output_arr = [0] * n
    
    print(f"\n{'='*60}")
    print(f"INITIAL ARRAYS")
    print(f"{'='*60}")
    print(f"Input Array:     {arr}")
    print(f"Auxiliary (C):   {count_arr} (Initialized to 0)")
    print(f"Output Array:    {output_arr}")
    print("-" * 60)

    print(f"\n{'*'*20} STEP 1: Count Frequencies {'*'*20}")
    for num in arr:
        count_arr[num] += 1
        print(f"Read number {num:<2} -> Increment index {num} in Aux Array")
        print(f"Auxiliary (C):   {count_arr}")
    
    print("-" * 60)

    print(f"\n{'*'*20} STEP 2: Accumulate Counts {'*'*20}")
    for i in range(1, len(count_arr)):
        old_val = count_arr[i]
        count_arr[i] += count_arr[i-1]
        print(f"Index {i}: Add prev value ({count_arr[i-1]}) to current ({old_val}) -> New: {count_arr[i]}")
        print(f"Auxiliary (C):   {count_arr}")

    print("-" * 60)

    print(f"\n{'*'*20} STEP 3: Build Output Array {'*'*20}")
    i = n - 1
    while i >= 0:
        current_num = arr[i]
        
        position = count_arr[current_num] - 1
        
        # Place item in Output Array
        output_arr[position] = current_num
        
        count_arr[current_num] -= 1
        
        print(f"Read {current_num} from Input | Place at Index {position} in Output | Decr Aux index {current_num}")
        print(f"Output Array:    {output_arr}")
        print(f"Auxiliary (C):   {count_arr}")
        print("." * 40)
        i -= 1

    return output_arr

size = 10
input_data = [random.randint(0, 9) for _ in range(size)]

sorted_data = counting_sort(input_data)

print(f"\n{'='*60}")
print("FINAL RESULT")
print(f"{'='*60}")
print(f"Original: {input_data}")
print(f"Sorted:   {sorted_data}")