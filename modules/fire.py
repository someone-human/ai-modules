def generate(img):
    p = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r = 200 + (x % 55)
            g = (y * 2) % 80
            b = 0
            p[x, y] = (r, g, b)
    return img
