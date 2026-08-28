from setuptools import setup

with open('README.md') as f:
    readme = f.read()

setup(
    version='2.0.0',
    name='Fever-FuelSDK',
    description='Fever Salesforce Marketing Cloud Fuel SDK for Python',
    long_description=readme,
    long_description_content_type="text/markdown",
    author='Feverup',
    py_modules=['ET_Client'],
    packages=['FuelSDK'],
    url='https://github.com/Feverup/FuelSDK-Python',
    license='MIT',
    python_requires='>=3.11',
    install_requires=[
        'PyJWT>=2.8.0',
        'requests>=2.18.4',
        'suds>=1.2.0',
    ],
    extras_require={
        'dev': [
            'pytest>=7.0.0',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Topic :: Software Development :: Libraries',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
    ],
)
