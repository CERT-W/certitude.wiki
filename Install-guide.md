This section describes how to install CERTitude on Windows and Linux hosts. However, the reader should keep in mind that some features are not fully implemented on Linux hosts yet.

## Installation requirements
The following pieces of software and libraries are required:
* Python, at least in version `2.7.9`, with standard utilities (`pip`, `easy_install`) registered in the PATH;
* OpenSSL, with `openssl.exe` / `openssl` registered in the PATH, if you want SSL support;
* The `virtualenv` Python library.

## Clone from Github and submodule notice
CERTitude now relies on **submodules**, which are third-party repositories also stored on Github. **If you already have a local copy of CERTitude**, make sure submodules are enabled and up-to-date with the following command:
```
git submodule init
git submodule update
```
If you consider cloning CERTitude, use the following command instead:
```
git clone --recurse-submodules https://github.com/CERT-W/certitude.git
```

## Installing on Windows
Follow the following steps to install CERTitude on your Windows host:
```
REM setup VirtualEnv
virtualenv .
Scripts\activate.bat

REM install dependencies
cd dist

REM upgrade pip
pip install –-upgrade pip

REM install fixed deps
pip install lxml-3.6.0-cp27-none-win32.whl
easy_install pycrypto-2.6.1.win32-py2.7.exe

REM install plyara
cd dist/plyara
python setup.py build && python setup.py install
cd ..

REM install the rest
pip install –r requirements.txt
cd ..
```

## Installing on Linux
Follow the following steps to install CERTitude on your Linux host:
```
# Install python-dev for pycrypto
sudo apt-get install python-dev

# Setup virtualenv
virtualenv .
. ./bin/activate

# Upgrade pip
pip install –-upgrade pip

# Install dependencies
cd dist

# Install plyara
cd dist/plyara
python setup.py build && python setup.py install
cd ..

# Install the rest
pip install –r requirements.txt
cd ..
```