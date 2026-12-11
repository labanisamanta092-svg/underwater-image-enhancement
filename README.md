# Underwater Image Enhancement System

## Project Overview
This project improves the visual quality of underwater images using Python and OpenCV.

## Objectives
- Improve image contrast.
- Enhance colour saturation.
- Improve the visual appearance of underwater images.

## Technologies Used
- Python
- OpenCV
- NumPy
- Matplotlib
- Google Colab

## Methodology
1. Convert the input image into LAB colour space.
2. Apply CLAHE to the L channel for contrast enhancement.
3. Convert the enhanced image into HSV colour space.
4. Adjust the saturation channel.
5. Save the enhanced image.

## Dataset
The system was tested on 890 underwater PNG images.

## Evaluation Results

| Metric | Original | Enhanced |
|---|---:|---:|
| Brightness | 108.45 | 103.41 |
| Contrast | 36.32 | 43.90 |
| Colourfulness | 39.02 | 46.92 |

## Results
Average contrast increased by approximately 20.89%, while colourfulness increased by approximately 20.24%.

These statistics describe changes in image appearance. They do not independently prove restoration accuracy.

## Limitations
- No paired ground-truth reference images were available.
- The method performs visual enhancement, not complete physical restoration or guaranteed haze removal.

## Future Scope
- Test on more underwater datasets.
- Explore advanced dehazing methods.
- Develop a web-based image enhancement application.
