from setuptools import setup, find_packages

setup(
    name="myapp",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "prettytable"
    ],
    entry_points={
        "console_scripts": [
            "zenapp=myapp.head_file:main"
        ]
    },
)
