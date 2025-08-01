import os
import io
import re
import base64
from typing import Any
from PIL import Image
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from utils import (
    remove_base64_prefix, baseheight, get_base64_str, base64_to_bytes, 
    run_segmentation, run_OCR, run_object_detection, measure_bar, cleanup, create_dir
)
from size_measurement import main

app = FastAPI()

class Base64(BaseModel):
    base64: str

class ScaleReadings(BaseModel):
    bar_width: Any
    digit: Any
    unit: Any


@app.options("/{full_path:path}")
async def options_handler(full_path: str):
    return JSONResponse(status_code=200, content="OK")


# @app.post("/segment/")
# async def segment(f: Base64):
#     try:
#         image_data = remove_base64_prefix(f)
#         im = Image.open(base64_to_bytes(image_data)).convert('RGB')
#         os.makedirs('Mask_RCNN/images', exist_ok=True)
#         im.save('Mask_RCNN/images/test_img.jpg')

#         base64_string, width, height = run_segmentation()

#         # Cleanup files after processing
#         os.remove("Mask_RCNN/images/test_img.jpg")
#         if os.path.exists("Mask_RCNN/visualizations/inference_image.png"):
#             os.remove("Mask_RCNN/visualizations/inference_image.png")

#         return {'base64': base64_string, 'width': width, 'height': height}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

@app.post("/segment/")
async def segment(f: Base64):
    try:
        image_data = remove_base64_prefix(f)
        im = Image.open(base64_to_bytes(image_data)).convert('RGB')

        # Ensure necessary directories exist
        os.makedirs('Mask_RCNN/images', exist_ok=True)
        os.makedirs('Mask_RCNN/visualizations', exist_ok=True)

        im.save('Mask_RCNN/images/test_img.jpg')

        base64_string, width, height = run_segmentation()

        # Cleanup files after processing
        os.remove("Mask_RCNN/images/test_img.jpg")

        inference_img_path = "Mask_RCNN/visualizations/inference_image.png"
        if os.path.exists(inference_img_path):
            os.remove(inference_img_path)
        else:
            print(f"⚠️ Warning: {inference_img_path} not found.")

        return {'base64': base64_string, 'width': width, 'height': height}

    except Exception as e:
        print(f"❌ Error in /segment/: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/detect/")
async def object_detect(f: Base64):
    try:
        image_data = remove_base64_prefix(f)
        im = Image.open(base64_to_bytes(image_data)).convert('RGB')
        create_dir('label_scale_bar_detector/images')
        im.save('label_scale_bar_detector/images/test_img.jpg')

        base64_string, width, height = run_object_detection()
        text, digit, unit = run_OCR()
        bar_width = measure_bar()

        cleanup()

        return {'base64': base64_string, 'width': width, 'height': height,
                'OCR': {'label': text, 'digit': digit, 'unit': unit, 'bar_width': bar_width}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/plot-size/")
async def plot(f: ScaleReadings):
    try:
        main('Mask_RCNN/masks', 'Mask_RCNN/object_classes/class_ids.json', f.bar_width, f.digit, f.unit)
        img = Image.open("./plot/plot.jpg")
        base64_string, width = get_base64_str(img)
        return {'base64': base64_string, 'width': width, 'height': baseheight}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ✅ Enable CORS for allowed origins
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ✅ Allow all origins (for testing, restrict later)
    allow_credentials=True,
    allow_methods=["OPTIONS", "GET", "POST", "PUT", "DELETE"],  # ✅ Explicitly list methods
    allow_headers=["*"],  # ✅ Allow all headers
)

print('✅ CORS is permanently enabled!')
