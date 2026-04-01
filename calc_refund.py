def calculate_refund(total_premium, elapsed_days, total_days, method="pro-rata"):
    """
    Calculates the refund amount for an insurance policy cancellation.
    
    Args:
        total_premium (float): The total cost of the policy.
        elapsed_days (int): Days the policy was active.
        total_days (int): Total durataion of the policy term.
        method (str): 'pro rata' (standard) or 'short-rate' (includes penalty).
    
    Returns:
        float: The calculated refund amount, rouded to two decimal places.
    """
    if total_days <= 0:
        raise ValueError("Total days must be greater than zero.")
    if elapsed_days > total_days:
        raise ValueError("Elapsed days cannot exceed total policy days.")
    
    pro_rata_earned = (elapsed_days / total_days) * total_premium
    
    if method == "short-rate":
        # Short_rate is typically a penalty equal to 10% of the unearned premium
        unearned = total_premium - pro_rata_earned
        penalty = unearned * 0.10
        earned = pro_rata_earned + penalty
    else:
        earned = pro_rata_earned
    
    return round(total_premium - earned, 2)

print(calculate_refund(1000, 100, 365, method="short-rate"))
