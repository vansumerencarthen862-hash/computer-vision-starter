import argparse
from pathlib import Path

import cv2


def process_image(input_path: Path, output_path: Path) -> None:
    image = cv2.imread(str(input_path))
    if image is None:
        raise FileNotFoundError(
            f"Could not read image: {input_path}. Check the path and file format."
        )

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, threshold1=100, threshold2=200)

    if not cv2.imwrite(str(output_path), edges):
        raise RuntimeError(f"Could not save output image: {output_path}")

    print(f"Saved edge image to: {output_path.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="A simple computer vision starter using OpenCV."
    )
    parser.add_argument("image", help="Path to the input image")
    parser.add_argument(
        "--output",
        default="output_edges.jpg",
        help="Output image path (default: output_edges.jpg)",
    )
    args = parser.parse_args()

    process_image(Path(args.image), Path(args.output))


if __name__ == "__main__":
    main()
