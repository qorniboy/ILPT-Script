import cv2
import sys

img = cv2.imread("template.png")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

filename = "sample-php.txt"
with open(filename, 'r', encoding='utf-8') as file:
        filestr = file.read()

to_encode = filestr

def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)

binary_secret = text_to_binary(to_encode)
h, w, _ = img.shape
image_len = h*w*3

if (len(binary_secret) > image_len):
    print("file to encode too big")
    sys.exit()
    

def lsb_encode(image, binary_secret): 
    data_index = 0
    h, w, _ = image.shape

    for row in range(h):
        for col in range(w):
            for channel in range(3):  # R, G, B
                if data_index < len(binary_secret):
                    image[row, col, channel] = (image[row, col, channel] & 0XFE) | int(binary_secret[data_index])
                    data_index += 1
                else:
                    print(image)
                    print("Index start of file" + filename + " is 0 to "+str(data_index))
                    return image
    
    return image

test = lsb_encode(img, binary_secret)

cv2.imwrite("encoded.png",test)