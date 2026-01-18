# Write your corrected implementation for Task 1 here.
# Do not modify `task1.py`.

   #Calculates the average value of non-cancelled orders.
   #nvalid order data raises an error and cancelled orders are ignored.

def calculate_average_non_cancelled_order_value(orders):
    if not orders:
        raise ValueError("Cannot calculate average: orders list is empty")
    
    total = 0
    count = 0
    
    for i, order in enumerate(orders):
        # Validate order structure
        if not isinstance(order, dict):
            raise TypeError(f"Order at index {i} is not a dictionary")
        
        # Validate status field
        if "status" not in order:
            raise KeyError(f"Order at index {i} is missing 'status' field")
        
        status = order["status"]
        if not isinstance(status, str):
            raise TypeError(f"Order at index {i} has non-string status: {type(status).__name__}")
        
        # Skip cancelled orders
        if status.lower() == "cancelled":
            continue
        
        # Validate amount field
        if "amount" not in order:
            raise KeyError(f"Order at index {i} is missing 'amount' field")
        
        amount = order["amount"]
        if not isinstance(amount, (int, float)):
            raise TypeError(f"Order at index {i} has invalid amount type: {type(amount).__name__}")
        
        if amount < 0:
            raise ValueError(f"Order at index {i} has negative amount: {amount}")
        
        total += amount
        count += 1
    
    if count == 0:
        raise ValueError("Cannot calculate average: no valid orders found (all orders are cancelled)")
    
    return total / count