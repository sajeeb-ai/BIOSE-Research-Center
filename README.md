# BIOSE-Research-Center

## ECG-Based Outcome Prediction for Cardiac Arrest Patients Using 1D-CNN and Wavelet Transform

I built a machine learning system to predict whether patients would have a good or poor outcome after a cardiac arrest, using ECG data from the I-CARE database on PhysioNet. Starting with one-hour ECG recordings and clinical outcome data for 99 patients, I processed the raw signals to make them suitable for analysis. This involved cleaning the data by resampling it to 45 Hz, using median filtering to remove noise, and applying a Butterworth low-pass filter to smooth the signals. To capture meaningful patterns, I used Continuous Wavelet Transform (CWT) with Morlet wavelets to extract time-frequency features, specifically the mean and variance of the coefficients. I then broke the ECG data into 30-second chunks with 5-second overlaps, creating a robust dataset of 22,566 training and 5,642 validation samples. I designed a 1D Convolutional Neural Network (1D-CNN) from scratch to classify outcomes based on these features. After training, the model hit a validation accuracy with solid precision, recall, and f-1 score for both outcome classes, as shown in a detailed classification report.
## Time Series Transformer (TST) 

## Password-Protected Photo Vault Web App

This repository now includes a lightweight Flask application that lets you host a private photo gallery behind a single shared password.

### Features
- Password gate for all routes
- Upload form with duplicate-name handling and file-type validation
- Responsive gallery layout that lists all stored photos
- Configurable secret key, password, and upload directory via environment variables

### Quickstart
1. Create and activate a virtual environment, then install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Set environment variables (optional—defaults shown):
   ```bash
   export ADMIN_PASSWORD="changeme"
   export SECRET_KEY="choose-a-secret"
   export UPLOAD_FOLDER="$(pwd)/uploads"
   ```
3. Run the development server:
   ```bash
   python app.py
   ```
4. Visit `http://localhost:5000`, enter the password, and start uploading photos. Images are stored on disk inside the configured upload folder.

> **Note:** Uploaded files are ignored by Git via `.gitignore` to avoid accidentally committing private photos. If you deploy the app, ensure the upload directory remains private and add HTTPS for security.
