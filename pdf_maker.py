import os
from PIL import Image
from PyPDF2 import PdfMerger


def image_to_pdf(image_path):
    image = Image.open(image_path)
    if image.mode != "RGB":
        image = image.convert("RGB")
    pdf_path = image_path.rsplit(".", 1)[0] + "_temp.pdf"
    image.save(pdf_path)
    return pdf_path


def merge_pdf(files, output_pdf="merged_output.pdf"):
    merger = PdfMerger()
    temp_files = []

    for file in files:
        ext = file.lower().split(".")[-1]
        if ext in ("jpg", "jpeg", "png", "bmp", "tiff"):
            print(f"Converting image: {file}")
            pdf_path = image_to_pdf(file)
            temp_files.append(pdf_path)
            merger.append(pdf_path)
        elif ext == "pdf":
            print(f"Adding PDF: {file}")
            merger.append(file)
        else:
            print(f"Skipping unsupported file type: {file}")

    merger.write(output_pdf)
    merger.close()

    for temp in temp_files:
        os.remove(temp)

    print(f"\n Merged successfully into '{output_pdf}'")


if __name__ == "__main__":
    # Manually input the files you want to merge into pdf
    files_to_merge = [
        "0.pdf",
        "1.jpeg",
        "2.jpeg",
        "3.jpeg",
        "4.jpeg",
        "5.jpeg",
        "6.jpeg",
    ]

    merge_pdf(files_to_merge, "final_output.pdf")
