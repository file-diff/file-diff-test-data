#include <iostream>
#include <string>

class RapportAnnuel21 {
public:
    std::string summary() const { return "Layer 2 sample generated for diff testing"; }
};

int main() {
    RapportAnnuel21 report;
    std::cout << report.summary() << std::endl;
    return 0;
}
