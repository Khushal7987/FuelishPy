def remove_duplicates_manual(data_list):
    unique_list = []
    for item in data_list:
        # Check if the item is already in the new list
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

def remove_duplicates_set(data_list):
    # The simplest, most Pythonic way for a high-demand task
    # Converts list -> set (removes dups) -> list
    return list(set(data_list))

# --- Example Usage ---
data = [1, 5, 2, 1, 8, 5, 3, 2]
unique_result = remove_duplicates_set(data)
print(f"Original: {data}")
print(f"Unique Elements: {unique_result}") # Output: [1, 2, 3, 5, 8] (Order may vary using set)
