#Bitwise swap
def bitwise_swap(a, b):
    print("Before swapping: a =", a, "b =", b)
    
    # Perform bitwise XOR operation to swap values
    a = a ^ b
    b = a ^ b
    a = a ^ b
    
    print("After swapping: a =", a, "b =", b)
# Example usage
bitwise_swap(5, 10)
