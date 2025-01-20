from PIL.Image import Resampling
from PIL import Image
import os

def crop(image_path, desired_height, desired_width):
    """
    Crops image to desired height and width using PIL.
    :param str image_path: path to image
    :param int desired_height: final height of cropped image
    :param int desired_width: final width of cropped image
    :return: image with desired height and width
    :rtype: PIL.Image
    :raises ValueError: if the image path doesn't exist
    """

    if os.path.exists(image_path):
        image = Image.open(image_path)
        if image.width == desired_width and image.height == desired_height:
            return image
        else:
            if image.width < desired_width or image.height < desired_height:
                image.resize((desired_height, desired_width), Resampling.LANCZOS)

            left = (image.width - desired_width) // 2
            top = (image.height - desired_height) // 2
            right = left + desired_width
            bottom = top + desired_height

            cropped_image = image.crop((left, top, right, bottom))

            cropped_image.show()

            return cropped_image
    else:
        return ValueError('Image does not exist!')