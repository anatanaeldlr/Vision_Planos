from setuptools import setup, find_packages

setup(
    name="vision_planos",
    version="1.0.0",
    description="Librería para detección de planos usando visión por computadora",
    author="Angel Arenas",
    
    packages=find_packages(),

    include_package_data=True,

    install_requires=[
        "numpy",
        "matplotlib",
        "opencv-python"
    ],

    python_requires=">=3.8",
)