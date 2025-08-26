list = list(range(1,11))

print(f"Original list: {list}")

#Method-1
# extracted_list = list[0:5:1]

#Method-2
# extracted_list = list[0:5]

#Method-3
extracted_list = list[:5]

print(f"Extracted first five elements: {extracted_list}")

reversed_list = extracted_list[::-1]
print(f"Reversed extracted elements: {reversed_list}")