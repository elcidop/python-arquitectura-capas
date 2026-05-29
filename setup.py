"""
Script de configuración para el paquete Python Main.
Ejecutar con: python setup.py install
"""

from setuptools import setup, find_packages

with open("README.txt", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="python-main",
    version="1.0.0",
    author="Estudiante de Programación",
    author_email="estudiante@example.com",
    description="Aplicación educativa de Python con estructura profesional",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/usuario/python-main",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Education",
        "Topic :: Education",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.25.0",
        "python-dotenv>=0.19.0",
        "PyYAML>=5.4",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.12.0",
            "black>=21.0",
            "flake8>=3.9.0",
        ],
    },
)
