#include <pybind11/pybind11.h>
#include <zmq.hpp>
#include <string>

namespace py = pybind11;

// Fonction d'exemple qui retourne ce qu'on lui envoie
std::string zmq_echo(const std::string &message) {
    return message;  // Dans un vrai code, tu pourrais utiliser zmq socket ici
}

// Liaison avec Python
PYBIND11_MODULE(pyzmq_native, m) {
    m.def("zmq_echo", &zmq_echo, "Fonction d'exemple qui renvoie le message");
}

