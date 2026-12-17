import cv2
import numpy as np


def display_image(title, image):
    """Utility function to display an image."""
    cv2.imshow(title, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
def get_odd_kernel_size(prompt, default=5):
    """Prompt for an odd, positive kernel size."""
    try:
        value = int(input(prompt).strip() or str(default))
    except ValueError:
        print(f"Invalid value; using default kernel size {default}.")
        return default

    if value < 1:
        print("Kernel size must be positive; using default.")
        return default
    if value % 2 == 0:
        value += 1
        print(f"Kernel size was even; adjusted to {value}.")
    return value


def interactive_edge_detection(image_path):
    """Interactively apply edge detection and smoothing filters."""
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Image not found!")
        return

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display_image("Original Grayscale Image", gray_image)

    while True:
        print("\nSelect an option")
        print("1. Sobel Edge Detection")
        print("2. Canny Edge Detection")
        print("3. Laplacian Edge Detection")
        print("4. Gaussian Smoothing")
        print("5. Median Filtering")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            sobel_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
            sobel_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
            sobel_x = cv2.convertScaleAbs(sobel_x)
            sobel_y = cv2.convertScaleAbs(sobel_y)
            combined_sobel = cv2.bitwise_or(sobel_x, sobel_y)
            display_image("Sobel Edge Detection", combined_sobel)

        elif choice == "2":
            print("Adjust thresholds for Canny (default: 100 and 200)")
            try:
                lower_tresh = int(input("Enter lower threshold (100): ").strip() or "100")
                upper_tresh = int(input("Enter upper threshold (200): ").strip() or "200")
            except ValueError:
                print("Invalid threshold; using 100 and 200.")
                lower_tresh, upper_tresh = 100, 200

            lower_tresh = max(0, lower_tresh)
            upper_tresh = max(lower_tresh, upper_tresh)
            edges = cv2.Canny(gray_image, lower_tresh, upper_tresh)
            display_image("Canny Edge Detection", edges)

        elif choice == "3":
            laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
            laplacian = cv2.convertScaleAbs(laplacian)
            display_image("Laplacian Edge Detection", laplacian)

        elif choice == "4":
            kernel_size = get_odd_kernel_size(
                "Enter kernel size (odd number, default 5): ", 5
            )
            blurred = cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
            display_image("Gaussian Smoothed Image", blurred)

        elif choice == "5":
            kernel_size = get_odd_kernel_size(
                "Enter kernel size (odd number, default 5): ", 5
            )
            median_filtered = cv2.medianBlur(image, kernel_size)
            display_image("Median Filtered Image", median_filtered)

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 6.")
interactive_edge_detection('download.jpeg')       