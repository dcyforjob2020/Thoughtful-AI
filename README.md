# Package Sorting Function
This project implements a Python function `sort(width, height, length, mass)` for Thoughtful’s robotic automation factory. The function dispatches packages into the correct stack based on their volume, dimensions, and mass. A package is bulky if its volume is greater than or equal to 1,000,000 cm³ or if any dimension is greater than or equal to 150 cm. A package is heavy if its mass is greater than or equal to 20 kg. Packages that are neither bulky nor heavy are classified as `STANDARD`. Packages that are either bulky or heavy are classified as `SPECIAL`. Packages that are both bulky and heavy are classified as `REJECTED`. The implementation uses a ternary operator as required by the prompt:

def sort(width: float, height: float, length: float, mass: float) -> str:
    volume = width * height * length
    bulky = volume >= 1_000_000 or max(width, height, length) >= 150
    heavy = mass >= 20
    return "REJECTED" if (bulky and heavy) else ("SPECIAL" if (bulky or heavy) else "STANDARD")

To test the function, run the script with sample cases:

python sort_packages.py

The expected output is:

Case 1: OK -> STANDARD
Case 2: OK -> SPECIAL
Case 3: OK -> SPECIAL
Case 4: OK -> SPECIAL
Case 5: OK -> REJECTED
Case 6: OK -> SPECIAL
Case 7: OK -> STANDARD
ALL TESTS PASSED

Files included are `sort_packages.py` containing the implementation and tests, and `README.md` containing documentation. Developed by Jackie Yang. LinkedIn: https://www.linkedin.com/in/jackieyang9457 GitHub: https://github.com/dcyforjob2020 Email: dcyforjob2020@gmail.com
