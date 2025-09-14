import argparse
import cv2 as cv
import glob
import numpy as np
import os


DIR_PTRN_IN = "in/*.[Jj][Pp][Gg]"
DIR_OUT = "out"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("dx", help="> 0 to right, < 0 to left", type=int)
    parser.add_argument("dy", help="> 0 to bottom, < 0 to top", type=int)
    args = parser.parse_args()

    for fin in glob.glob(DIR_PTRN_IN):
        print(fin)
        img = cv.imread(fin)

        height, width = img.shape[:2]
        mat = np.float32([[1, 0, args.dx], [0, 1, args.dy]])
        afin_img = cv.warpAffine(img, mat, (width, height))

        cv.imwrite(os.path.join(DIR_OUT, os.path.basename(fin)), afin_img)


if __name__ == "__main__":
    main()
    print("Completed")
