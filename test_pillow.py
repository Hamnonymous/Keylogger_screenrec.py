from PIL import ImageGrab

# Take full screen screenshot
img = ImageGrab.grab()

# Save the screenshot
img.save("screenshot.png")

# Show the screenshot
img.show()
