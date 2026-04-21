#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double price;
    int quantity;

    cout << "Enter price: ";
    cin >> price;

    cout << "Enter quantity: ";
    cin >> quantity;

    if (price < 0 || quantity < 0) {
        cout << "Invalid input!" << endl;
        return 0;
    }

    double total = price * quantity;

    cout << fixed << setprecision(2);
    cout << "Total: " << total << endl;

    return 0;
}