# ASSAN

ASSAN is a web application for TEM (Transmission Electron Microscopy) image extraction and analysis. It provides tools for scale bar detection, OCR, and mask generation using deep learning models.

## Features

- **Web Client**: React-based frontend for uploading and visualizing TEM images.
- **Server**: Python backend for image processing, scale bar detection, OCR, and mask generation.
- **Mask RCNN Integration**: Deep learning-based segmentation for TEM images.
- **Scale Bar Detection**: Automated detection and localization of scale bars in images.
- **OCR**: Extracts text from images using OCR models.
- **Visualization**: Interactive display of processed images and results.

## Folder Structure

```
TEMExtraction-webapp/
├── client/         # React frontend
│   ├── src/        # Source code for UI components
│   ├── public/     # Static assets
│   └── build/      # Production build
├── server/         # Python backend
│   ├── main.py     # Entry point for backend
│   ├── size_measurement.py
│   ├── utils.py
│   └── label_scale_bar_detector/ # Scale bar detection & OCR
│       ├── localizer/
│       ├── OCR/
│       └── ...
│   └── Mask_RCNN/  # Deep learning segmentation
├── plot/           # Example plots
├── requirements.txt
├── environment.yml
```

## Getting Started

### Prerequisites
- Node.js & npm (for client)
- Python 3.6+ (for server)
- Conda (recommended for environment management)

### Installation

#### 1. Clone the repository
```sh
git clone https://github.com/Aryan6227/ASSAN.git
cd ASSAN/TEMExtraction-webapp
```

#### 2. Set up Python environment
```sh
conda env create -f environment.yml
conda activate temextraction
pip install -r requirements.txt
```

#### 3. Install client dependencies
```sh
cd client
npm install
```

#### 4. Run the application
- **Start backend**
  ```sh
  cd ../server
  python main.py
  ```
- **Start frontend**
  ```sh
  cd ../client
  npm start
  ```

## Usage
- Upload TEM images via the web interface.
- View results including scale bar detection, OCR, and segmentation masks.

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License
This project is licensed under the MIT License.
