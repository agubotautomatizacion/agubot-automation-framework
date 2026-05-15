from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="agubot-automation-framework",
    version="1.0.0",
    author="Agubot",
    description="A modern automation framework for everything",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/tu-usuario/agubot-automation-framework",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet",
    ],
    python_requires=">=3.8",
    install_requires=[
        "python-dotenv>=1.0.0",
        "requests>=2.31.0",
        "pydantic>=2.5.0",
        "schedule>=1.2.0",
        "APScheduler>=3.10.4",
        "flask>=3.0.0",
        "sqlalchemy>=2.0.23",
        "loguru>=0.7.2",
        "click>=8.1.7",
    ],
)
