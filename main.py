hexValues = {
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "A": 10,
    "B": 11,
    "C": 12,
    "D": 13,
    "E": 14,
    "F": 15
}

def hexToRgb(hex):
    hexChars = list(hex)
    hexInts = []
    for char in hexChars:
        hexInts.append(hexValues[char])
        
    r = hexInts[0] * 16 + hexInts[1]
    g = hexInts[2] * 16 + hexInts[3]
    b = hexInts[4] * 16 + hexInts[5]
    rgb = [r, g, b]

    return rgb

def rgbToHsl(rgb):
    [r, g, b] = rgb
    r = r/255
    g = g/255
    b = b/255

    maxValue = max(r, g, b)
    minValue = min(r, g, b)
    delta = maxValue - minValue

    l = (maxValue + minValue) / 2

    if l == 0: s = 0
    elif l > 0.5: s = delta / (2 - maxValue - minValue)
    else: s = delta / (maxValue - minValue)

    if maxValue == minValue: h = 0
    elif maxValue == r: h = ((g - b) / delta) % 6
    elif maxValue == g: h = ((b - r) / delta) + 2
    else: h = ((r - g) / delta) + 4
    h = h * 60

    while h < 0 or h > 360:
        if h < 0: h = h + 360
        else: h = h - 360

    h = round(h)
    s = round(s * 100)
    l = round(l * 100)
    return f"hsl({h}, {s}%, {l}%)"

def hexToHsl(hex):
    rgb = hexToRgb(hex)
    return rgbToHsl(rgb)

colors = input("List:\n")
for color in colors.split(" "):
    print(hexToHsl(color))
