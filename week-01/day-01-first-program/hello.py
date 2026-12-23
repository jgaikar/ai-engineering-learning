city = "Novi"
temp_f = 70
temp_c = (temp_f-32) * 5/9
print(f"{city} is {temp_c:.2f}C")   

req_id = "REQ-101"
title = "State of Charge"
status = "Draft"
owner = "jgaikar"

print(f"[{req_id}] {title} | Status: {status} | Owner: {owner}")

priority = 1  # based on 1- top, 2 - mid, 3- low

print(f"[{req_id}] {title} | Status: {status} | Owner: {owner} | Priority: {priority}")