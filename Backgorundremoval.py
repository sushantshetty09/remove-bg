from rembg import remove
from PIL import Image

input= Image.open("reference.png")
output=remove(input)
output.save("resultant.png")