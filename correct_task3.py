# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.

   #Calculate the average of valid numeric measurements in a list.
   #Ignores None and non-numeric values.
   #Returns None if no valid measurements are present.

def average_valid_measurements(values):
    total = 0
    count = 0

    for v in values:
        try:
            if v is not None:
                total += float(v)
                count += 1
        except (ValueError, TypeError):
            continue

    if count == 0:
        return None 
    return total / count

