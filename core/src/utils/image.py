import io
from PIL import Image

image = Image.open(r'C:\Users\Admin\Pictures\abc.png')

bytesarr = io.BytesIO()

newImage = image.save(bytesarr, format='PNG')
bytedata= bytesarr.getvalue()
print(bytedata)