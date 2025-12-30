import sys

def generate_jagged_array(n, fill_char):

    result = []
    for i in range(n):
        row = []
        for j in range(n):
            # Βεπυν³ ησαφ³
            if i <= n // 2:
                if j < n // 2 - i or j > n - 1 - (n // 2 - i):
                    row.append(j)
            # Νθζν³ ησαφ³
            else:
                if j < i - n // 2 or j > n - 1 - (i - n // 2):
                    row.append(j)
        result.append(row)
    return result

def main():
    try:
        n = int(input("Enter matrix size: "))
        fill_char = input("Enter fill character: ")

        if fill_char == "" or len(fill_char) != 1:
            print("Error: only one fill character allowed.")
            sys.exit(1)

        jagged_array = generate_jagged_array(n, fill_char)

        print("\nGenerated array:\n")

        for row in jagged_array:
            line = ""
            for j in range(n):
                if j in row:
                    line += fill_char + " "
                else:
                    line += "  "
            print(line.rstrip())

    except ValueError:
        print("Error: size must be an integer.")
        sys.exit(1)

if __name__ == "__main__":
    main()
