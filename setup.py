from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="intrusion-detection-system",
    version="1.0.0",
    author="[Your Name]",
    author_email="[your.email@example.com]",
    description="Advanced Intrusion Detection System using Deep Learning",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="[Your GitHub Repository URL]",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Security",
        "Topic :: System :: Networking :: Monitoring",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    keywords="intrusion detection, deep learning, cybersecurity, machine learning, neural networks",
    project_urls={
        "Bug Reports": "[Your GitHub Repository URL]/issues",
        "Source": "[Your GitHub Repository URL]",
        "Documentation": "[Your GitHub Repository URL]/blob/main/README.md",
    },
) 