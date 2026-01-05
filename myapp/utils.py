from io import BytesIO
from django.core.files import File
from PIL import Image

def compress_image(image):
    """
    Compresses the given image and converts it to WebP format.
    Resizes the image if width exceeds 800px.
    Returns a Django File object.
    """
    im = Image.open(image)
    if im.mode != 'RGB':
        im = im.convert('RGB')
    
    # Resize if width > 800
    if im.width > 800:
        output_size = (800, int((800 / im.width) * im.height))
        im = im.resize(output_size, Image.Resampling.LANCZOS)
    
    im_io = BytesIO()
    im.save(im_io, name='image.webp', format='WEBP', quality=70)
    new_image = File(im_io, name=image.name.split('.')[0] + '.webp')
    return new_image
