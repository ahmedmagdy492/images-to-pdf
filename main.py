from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from PIL import Image
import os
import io

# Define input folder and output file
image_folder = "Contract"
output_pdf = "contract.pdf"

# Collect and sort image files numerically
files = sorted(
    [f for f in os.listdir(image_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))],
    key=lambda x: int(os.path.splitext(x)[0])  # works with "1.jpg", "2.png", etc.
)

# Create canvas
c = canvas.Canvas(output_pdf, pagesize=letter)
page_width, page_height = letter

# Process each image
for filename in files:
    filepath = os.path.join(image_folder, filename)
    img = Image.open(filepath)

    if img.mode != 'RGB':
        img = img.convert('RGB')

    # Resize image to fit page while preserving aspect ratio
    img_width, img_height = img.size
    aspect = img_height / img_width

    new_width = page_width
    new_height = new_width * aspect
    if new_height > page_height:
        new_height = page_height
        new_width = new_height / aspect

    x = (page_width - new_width) / 2
    y = (page_height - new_height) / 2

    # Save image to BytesIO and wrap with ImageReader
    img_buffer = io.BytesIO()
    img.save(img_buffer, format='JPEG', quality=60)
    img_buffer.seek(0)

    image_reader = ImageReader(img_buffer)

    # Draw image and create new page
    c.drawImage(image_reader, x, y, width=new_width, height=new_height)
    c.showPage()

# Finalize and save the PDF
c.save()
print("✅ PDF successfully created as:", output_pdf)
