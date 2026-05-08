Vision Planos

Author:
Angel Arenas
Alexa Davila
Viridiana Ruiz

Project Description:
Vision Planos is a Python library designed to detect planes in images using computer vision techniques.
The system processes images through different modules that identify edges, lines, corners, and intersections, enabling the analysis of geometric structures.

---

Project Objectives:

The main goal of this project is to develop a modular tool capable of:

* Detecting edges in images
* Identifying lines
* Detecting relevant corners
* Computing intersections between lines
* Applying affine transformations
* Visualizing the results

---

Requirements:

To run this project, the following are required:

* Python 3.10
* Conda (Anaconda or Miniconda)

---

Installation Instructions:

1. Open a terminal (Anaconda Prompt or Command Prompt).

2. Navigate to the project folder. Example:

cd path/to/vision_planos

3. Create the Conda environment using the provided file:

conda env create -f environment.yml

This will automatically install all required dependencies such as numpy, matplotlib, opencv, and spyder.

4. Activate the environment:

conda activate vision_planos_env

After activation, the project is ready to run.

---

How to Run the Project:

With the environment activated, execute:

python examples/demo.py

This script loads a sample image and performs edge detection.

---

Using the Project in Spyder:

1. Activate the environment:

conda activate vision_planos_env

2. Launch Spyder from the same terminal:

spyder

3. Inside Spyder:

* Open the project folder
* Open the file examples/demo.py
* Run the script using the Run button

4. Make sure Spyder is using the correct interpreter:

Go to Tools → Preferences → Python Interpreter
Select the environment: vision_planos_env

---

Project Structure:

vision_planos/

* vision_planos/ (main source code)
* demo.py (one example)
* data/ (sample image)
* environment.yml (environment configuration)
* setup.py (package configuration)
* README.md (documentation)

---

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

---

Notes:

* The project is designed to run inside a Conda environment.
* No manual installation of libraries is required.
* Make sure the file plano.jpg is located inside the data folder.
