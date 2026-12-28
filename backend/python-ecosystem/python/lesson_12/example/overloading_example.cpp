#include <iostream>
using namespace std;

class MathUtils {
public:
    int add(int a, int b) {
        return a + b;
    }

    double add(double a, double b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }
};

// Dastur ishga tushadigan asosiy joy
int main() {
    MathUtils math; // C++ da obyekt shunday yaratiladi ('new' shart emas)

    cout << "2 ta butun son: " << math.add(5, 10) << endl;
    cout << "2 ta kasr son: " << math.add(5.5, 2.3) << endl;
    cout << "3 ta butun son: " << math.add(1, 2, 3) << endl;

    return 0;
}


// g++ overloading_example.cpp -o overloading_example
// ./overloading_example
