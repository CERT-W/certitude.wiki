## Installation guide
This section describes how to install CERTitude on Windows and Linux hosts. However, the reader should keep in mind that some features are not fully implemented on Linux hosts yet.

### Installation requirements
The following pieces of software and libraries are required:
* Python, at least in version `2.7.9`, with standard utilities (`pip`, `easy_install`) registered in the PATH;
* OpenSSL, with `openssl.exe` / `openssl` registered in the PATH, if you want SSL support;
* The `virtualenv` Python library.

### Clone from Github and submodule notice
CERTitude now relies on **submodules**, which are third-party repositories also stored on Github. **If you already have a local copy of CERTitude**, make sure submodules are enabled and up-to-date with the following command:
```
git submodule init
git submodule update
```
If you consider cloning CERTitude, use the following command instead:
```
git clone --recurse-submodules https://github.com/CERT-W/certitude.git
```

### Installing on Windows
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

### Installing on Linux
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

## Initializing the database
The database needs to be initialized before you can use CERTitude. In particular, a first account must be created, as well as the encryption master key.
In order to do so, run `python main.py run –c init`
Please note than future execution of this command will have no effect if the `data.db` file is already present and may corrupt it.

## (Optional) Configure SSL
If you want to enable SSL support, make sure that you have openssl.exe or openssl in your PATH. Then run:

```
REM on Windows
cd ssl
gen-cert-for-me.bat
```
```
# On Linux
cd ssl
./gen-cert-for-me.bat
```
Then, open the config.py file and modify the following lines:
```
USE_SSL = True
SSL_KEY_FILE = '/path/to/key'
SSL_CERT_FILE = '/path/to/cer'
```

## Starting the web interface
In order to configure CERTitude scanning environment, you will have to use the web interface which acts as a frontend to access the backend database.
To start the web interface:
python main.py run –c interfce
This command starts a web server on your local IP on port 5000. You still need to open your browser to access it at http://localhost:5000 (or https://localhost:5000 if SSL is enabled). See chapter 3 for detailed explanations on how to use the web interface.

## Run a scanner instance
Once you have configured your scans, you will be able to launch scanner instances. Open a terminal and execute:
* To run an “IOC scanner” instance: `python main.py run –c iocscan`
* To run a “Hash scanner” instance: `python main.py run –c hashscan`
