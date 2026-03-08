#include <iostream>
#include <string>

class ResumenCliente31 {
public:
    std::string summary() const { return "Layer 3 sample generated for diff testing"; }
};

int main() {
    ResumenCliente31 report;
    std::cout << report.summary() << std::endl;
    return 0;
}
