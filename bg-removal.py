from remgb import remove
from PIL import Image

input=Image.open("reference.png/jpg/jepg")
output=  remove(input)
output.save("resultant.png")
