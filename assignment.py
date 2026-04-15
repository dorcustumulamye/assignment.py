# # def clean_database(record_ids):
# # # Requirement: Remove all odd numbers from the list
# # for record_id in record_ids:
# # if record_id % 2 != 0:
# # record_ids.remove(record_id)
# # return record_ids
# # # Test Case
# # data = [1, 3, 4, 6, 7, 9, 10]
# # cleaned = clean_database(data)
# # print(f"Final List: {cleaned}")
# # # EXPECTED: [4, 6, 10]
# # # ACTUAL: [3, 4, 6, 9, 10]

   



"""
TASK 2: DEBUGGER ANALYSIS

1. THE OBSERVATION:
Using the VS Code Debugger, the logic first skipped a number at index 1.
Initially, index 0 is 1 (odd). When record_ids.remove(1) is called, 
the list collapses to [3, 4, 6, 7, 9, 10]. 
The loop then moves to the "next" iteration (index 1). However, because of 
the collapse, the number 3 is now at index 0. The pointer moves to index 1, 
which is now 4, effectively jumping right over the 3.

2. THE "WHY":
When you remove an item from a list while moving forward, all elements to 
the right of the removed item shift one position to the left to fill the gap. 
The iterator, however, doesn't care about the shift—it simply increments 
to the next index. 
This makes the pointer "blind" because the element that was at 'i + 1' 
slides into 'i', but the loop is already looking at the 'new i + 1'.

3. THE FIX:
- Approach 1 (Reverse Loop): By starting at the end of the list and moving 
  toward index 0, removing an item only shifts elements that we have 
  already checked. The indices of the items yet to be inspected remain 
  unchanged.
- Approach 2 (New List): This avoids the "shifting" problem entirely by 
  filtering the data into a brand-new collection, leaving the original 
  structure (and its indices) untouched during the iteration process.
"""

def clean_database_inplace(record_ids):
    
    for i in range(len(record_ids) - 1, -1, -1):
        if record_ids[i] % 2 != 0:
            record_ids.pop(i)
    return record_ids

def clean_database_immutable(record_ids):
   
    return [record_id for record_id in record_ids if record_id % 2 == 0]

# --- TEST CASE ---
data = [1, 3, 4, 6, 7, 9, 10]
# Using the immutable approach for the final result
cleaned = clean_database_immutable(data)

print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [4, 6, 10]