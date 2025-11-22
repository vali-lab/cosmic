cmake_minimum_required(VERSION 3.15)
project(mon_projet)

# Indiquer où trouver OpenSSL
set(OPENSSL_ROOT_DIR /usr/local/opt/openssl@3)
find_package(OpenSSL REQUIRED)

# Indiquer où trouver ZeroMQ
find_package(PkgConfig REQUIRED)
pkg_check_modules(ZEROMQ REQUIRED libzmq)

message(STATUS "OpenSSL include: ${OPENSSL_INCLUDE_DIR}")
message(STATUS "OpenSSL lib: ${OPENSSL_LIBRARIES}")
message(STATUS "ZeroMQ include dirs: ${ZEROMQ_INCLUDE_DIRS}")
message(STATUS "ZeroMQ libs: ${ZEROMQ_LIBRARIES}")

