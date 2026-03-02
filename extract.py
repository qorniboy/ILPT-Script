import cv2


def lsb_decode(image):
    bits = []

    h, w, _ = image.shape

    for row in range(h):
        for col in range(w):
            for channel in range(3):
                pixel = image[row, col, channel]
                bits.append(str(pixel & 1))

    # Join all bits into string
    binary_data = ''.join(bits)

    # Split into bytes
    bytes_list = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]

    message = ""
    for byte in bytes_list:
        message += chr(int(byte, 2))

    return message


# Load encoded image
img = cv2.imread("encoded.png")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

secret = lsb_decode(img)
print("Decoded message:", secret)