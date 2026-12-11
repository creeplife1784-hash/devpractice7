resolutions = [
    (1280, 720),
    (1920, 1080),
    (2560, 1440),
    (3840, 2160)
]
for wight, height in resolutions:
    pixel = wight * height
    print(f"Разрешение: {wight}x{height} - {pixel} пикселей")
print()
if (1920, 1080) in resolutions:
    print("Разрешение Full HD найдено")