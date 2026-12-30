# day11_list_dict4_range_squares_only.py

# 4. With range(): squares, and only even squares
squares = [n * n for n in range(1, 6)]  # squares of 1 to 5
even_squares = [n * n for n in range(1, 11) if n % 2 == 0]  # filter + transform
print("Squares:", squares)       # Output: Squares: [1, 4, 9, 16, 25]
print("Even squares:", even_squares)  # Output: Even squares: [4, 16, 36, 64, 100]