def print_mirrored_triangle(height):
    for i in range(1, height + 1):
        spaces = height - i
        stars = i
        print(' ' * spaces + '*' * stars)

print_mirrored_triangle(5)


