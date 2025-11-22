from setuptools import setup, Extension, find_packages
import os

zmq_native_module = Extension(
    'pyzmq_native',
    sources=[os.path.join('src', 'pyzmq_native.cpp')],  # fichier C++ natif
    include_dirs=[
        '/usr/local/Cellar/zeromq/4.3.5_2/include',
        '/usr/local/Cellar/libsodium/1.0.20/include',
        '/usr/local/opt/openssl@3/include'
    ],
    library_dirs=[
        '/usr/local/Cellar/zeromq/4.3.5_2/lib',
        '/usr/local/opt/openssl@3/lib'
    ],
    libraries=['zmq', 'ssl', 'crypto'],
    extra_compile_args=['-std=c++17'],
    language='c++'
)

setup(
    name='mon_projet',
    version='0.1',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    install_requires=[
        'pyzmq==27.1.0',
        'cryptography==46.0.3',
        'protobuf==6.33.1'
    ],
    ext_modules=[zmq_native_module],
)

