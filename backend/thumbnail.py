from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont


def create_thumbnail(
    text,
    output_file="thumbnail.jpg"
):

    image = Image.new(
        "RGB",
        (1280, 720),
        (15, 15, 15)
    )

    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype(
            "arial.ttf",
            90
        )

    except:
        font = ImageFont.load_default()

    draw.text(
        (80, 250),
        text[:30],
        fill=(255, 255, 0),
        font=font
    )

    image.save(output_file)

    return output_file