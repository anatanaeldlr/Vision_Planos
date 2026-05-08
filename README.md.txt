VISION PLANOS

Author:
Angel Arenas
Alexa Davila
Viridiana Ruiz

Project Description:

Vision Planos is a Python library designed to detect planes in images using computer vision techniques. The system processes images through different modules that identify edges, lines, corners, and intersections, enabling the analysis of geometric structures.

Project Objectives:

The main goal of this project is to develop a modular tool capable of:

Detecting edges in images
Identifying lines
Detecting relevant corners
Computing intersections between lines
Applying affine transformations
Visualizing the results

Requirements:

To run this project, the following are required:

Python 3.10

(Optional but recommended)

Conda (Anaconda or Miniconda)

Installation Instructions:

You can install the library directly from GitHub using pip.

Open a terminal (Command Prompt, PowerShell, or Anaconda Prompt).
(Optional) Create and activate a virtual environment:

Using Conda:

conda create -n vision_planos_env python=3.10
conda activate vision_planos_env

Install the library:

pip install git+https://github.com/anatanaeldlr/Vision_Planos

This will automatically install the project and its dependencies.

How to Run the Project:

After installation, you can create your own script or run an example.

Example:

python examples/demo.py

This script loads a sample image and performs edge detection.

Using the Project in Spyder:

Activate your environment:

conda activate vision_planos_env

Launch Spyder:

spyder

Inside Spyder:
Open your project or working folder
Create or open a script that uses the library
Run the script using the Run button
Make sure Spyder is using the correct interpreter:

Go to Tools → Preferences → Python Interpreter
Select the environment: vision_planos_env

Project Structure (Repository):

vision_planos/

vision_planos/ (main source code)
examples/demo.py (example script)
data/ (sample images)
setup.py (package configuration)
README.md (documentation)

Main Modules Description:

edges.py
Handles edge detection in images.

lines.py
Detects lines using transformation techniques.

corners.py
Identifies significant corners in the image.

intersections.py
Computes intersection points between detected lines.

affine.py
Applies geometric transformations such as rotation and scaling.

preprocessing.py
Loads and prepares images before processing.

visualize.py
Displays the results visually.

Notes:

The library is installed directly from GitHub using pip.
Dependencies are installed automatically during installation.
Make sure your scripts have access to the required image files (e.g., plano.jpg).
