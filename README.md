# NumPy Image Watermark

A foundational image processing project that blends a watermark/text image with a base image using Python, NumPy, and Pillow.

This project demonstrates how digital images can be represented as numerical arrays and modified through pixel-level operations. It combines two grayscale images using weighted blending to create a simple watermark effect.

---

## Overview

This project loads two grayscale images:

* a base image
* a watermark/text image

The images are converted into NumPy arrays, blended together using weighted pixel values, and then converted back into an image.

The main idea is based on this weighted blending formula:

```python
watermarked_image = watermark_image * 0.3 + base_image * 0.7
```

This means the watermark contributes 30% to the final image, while the base image contributes 70%.

For this version of the project, both input images are expected to have matching dimensions so their pixel arrays can be blended directly.

---

## Output Preview

### Base Image

![Base Image](images/im_3_gray.jpg)

### Watermark Image

![Watermark Image](images/text2.png)

### Final Output

![Watermarked Output](outputs/watermarked_image.png)

---

## Features

* Loads images using Pillow
* Converts images to grayscale
* Extracts pixel data from images
* Converts image data into NumPy arrays
* Blends two images using weighted pixel values
* Converts the blended array back into an image
* Saves and displays the final watermarked output

---

## Project Structure

```text
numpy-image-watermark/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── images/
│   ├── text2.png
│   └── im_3_gray.jpg
│
└── outputs/
    └── watermarked_image.png
```

---

## How It Works

The project follows a simple image processing pipeline:

1. Open the input images.
2. Convert both images to grayscale.
3. Read the pixel values from each image.
4. Convert the pixel data into NumPy arrays.
5. Blend the arrays using weighted pixel values.
6. Convert the blended array back to `uint8`, the standard image pixel format.
7. Reconstruct the final image from the processed array.
8. Save and display the result.

---

## Code Concept

The core part of the project is the weighted image blending operation:

```python
waterArr = imArrTxt * 0.3 + imArr2 * 0.7
```

In this line:

* `imArrTxt` represents the watermark image as pixel values.
* `imArr2` represents the base image as pixel values.
* `0.3` controls the visibility of the watermark.
* `0.7` controls the visibility of the base image.

After blending, the array is converted back to `uint8`:

```python
waterArr = waterArr.astype('uint8')
```

This is important because image pixel values should be stored as integer values between 0 and 255.

---

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the project with:

```bash
python main.py
```

After running the script, the output image will be saved in:

```text
outputs/watermarked_image.png
```

---

## Requirements

This project uses:

```text
numpy==2.2.4
Pillow==11.1.0
```

---

## Learning Outcomes

Through this project, I practiced:

* Basic image processing
* Working with grayscale images
* Using Pillow to open, convert, save, and display images
* Converting images into NumPy arrays
* Understanding pixel values as numerical data
* Applying weighted blending to image arrays
* Converting processed array data back into an image

---

## Project Goal

The goal of this project was to understand how digital images can be represented and processed as numerical data.

Instead of using a built-in watermarking function, this project manually blends pixel values from two grayscale images using NumPy. This approach demonstrates the connection between images, arrays, pixel intensity values, and basic computer vision concepts.

Through this project, I practiced how image processing operations can be built from simple mathematical operations applied directly to pixel data.
