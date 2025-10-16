import imageio.v3 as iio

# List of images that will be converted to gif
list_of_images = ['k1.jpg', 'k2.jpg', 'k3.jpg', 'k4.jpg']

images_arr = []

for filename in list_of_images:
    images_arr.append(iio.imread(filename))

iio.imwrite('animated.gif', images_arr, duration=300, loop=0)

print("Animated GIF (animated.gif) created successfully")