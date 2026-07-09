# CBCT mandibular canal segmentation
This project is currently in progress. I am setting up the dataset, checking the image and label structure, and preparing the first segmentation pipeline. Training results, evaluation metrics, and example outputs will be added once the data inspection and preprocessing steps are complete.

## About the project
This repository contains the code for a research project on mandibular canal segmentation in dental CBCT images.

The mandibular canal is an important structure in the lower jaw because it contains the inferior alveolar nerve. In dental implant planning, its location needs to be identified carefully so that implants can be placed safely and without damaging nearby nerves.

The goal of this project is to build a clear workflow for segmenting the mandibular canal from 3D CBCT scans. The work starts with dataset inspection and visualization, then moves toward preprocessing, model training, validation, and measurement analysis for implant planning.

## Dataset

This project uses the ToothFairy2 dataset, a public dental CBCT dataset created for segmentation of anatomical structures in 3D cone beam CT volumes.

The dataset contains 3D CBCT scans with voxel level annotations for several structures in the jaw and surrounding region. In this project, the main focus is the mandibular canal and nearby jaw structures that are relevant for dental implant planning.

The dataset is not included in this repository. 


## Research motivation

Manual analysis of CBCT scans can be time consuming and depends on the experience of the clinician. For implant planning, even small errors in locating the mandibular canal can matter, because the canal is close to the area where implants may be placed.

Some previous work has used 2D object detection to localize dental structures with bounding boxes. That can be useful for fast localization, but bounding boxes do not describe the full shape of the canal in 3D. In this project, I focus on segmentation because a segmentation mask gives a more detailed representation of the canal and can later be used for more meaningful measurements.

The broader aim is to move from simply finding the canal to understanding how the result could support safer implant planning.

## Research abstract

Accurate localization of the mandibular canal in CBCT imaging is important for dental implant planning and for reducing the risk of nerve injury. This project studies mandibular canal segmentation in 3D dental CBCT scans using the ToothFairy2 dataset. The workflow includes dataset inspection, preprocessing, segmentation model development, and quantitative evaluation.

Beyond segmentation itself, the project aims to use the predicted canal masks for implant planning analysis, including distance measurements between the canal and surrounding jaw structures. A second goal is to compare 3D segmentation with a simpler 2D detection style approach, to understand what anatomical information may be lost when the canal is represented only by bounding boxes.

## Planned contributions

The planned contributions of this project are:

1. A clear workflow for inspecting, preparing, and visualizing dental CBCT data.

2. A 3D mandibular canal segmentation pipeline using voxel level medical imaging data.

3. A measurement step for implant planning analysis, focused on distances between the mandibular canal and surrounding jaw structures.

4. A comparison between 3D segmentation and 2D detection style localization.

5. An error analysis to understand difficult cases, such as unclear canal boundaries, thin canal regions, image artifacts, and poor anatomical visibility.

## Why this project matters

This project is focused on a practical medical imaging problem where model accuracy alone is not enough. A useful result should be readable, checkable, and connected to the planning task.

The work is built around a few main ideas:

1. Understand the anatomy before modeling.

2. Inspect the data carefully before training.

3. Keep the workflow clear and reproducible.

4. Evaluate results with both numbers and visual checks.

5. Study failure cases, not only average scores.

6. Connect segmentation output to implant planning measurements.



## Installation

Create a virtual environment:


python -m venv .venv


.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt


The current requirements are only for dataset inspection and basic medical image handling. Training libraries will be added later when the model development stage begins.



## Disclaimer

This project is for research and educational purposes only. 
This repository is part of my medical imaging portfolio.
