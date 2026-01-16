import sys

def area_details(radius):
    return 3.14 * radius * radius

if __name__ == "__main__":
    radius = float(sys.argv[1])
    print(area_details(radius))
