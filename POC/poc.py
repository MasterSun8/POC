from enum import Enum
import cv2
import numpy as np
import matplotlib.pyplot as plot

class ColourSpace(Enum):
    BGR = -1
    RGB = 0
    HSV = 1
    YUV = 2
    RGBGS = 3
    YUVGS = 4

class POC:
    def __init__(self, imagePath = None, name = None):
        if imagePath:
            self.setImage(imagePath)
        self.imageName = imagePath if not name else name
        self.space = ColourSpace.RGB

    def setImage(self, imagePath):
        self.image = cv2.imread(imagePath)
        self.width, self.height, self.channels = self.image.shape
        self.imageName = imagePath

    def __copy__(self):
        new = type(self)()
        new.image = self.image.copy()
        new.imageName = self.imageName
        new.space = self.space
        return new

    def copy(self):
        return self.__copy__()

    def __repr__(self):
        return f'POC({self.imageName})'

    def show(self, rgb = None, name = None):
        name = self.imageName if not name else name
        imgcp = self.image.copy()
        if not rgb:
            cv2.imshow(name, imgcp)
            return
        for channel in rgb:
            for i in range(3):
                if i != channel:
                    imgcp[:, :, i] = 0
        cv2.imshow(name, imgcp)
        return
    
    def count(self, rgb = None):
        if not rgb:
            arr = [0] * 256
            for y in self.image:
                for x in y:
                    arr[x] += 1
        else:
            arr = [0, 0, 0] * 256
            for y in self.image:
                for x in y:
                    for channel in x:
                        arr[x][channel] += 1
        return arr
    
    def common(self, rgb=None):
        arr = self.count(rgb)
        # print(arr)
        if rgb:
            a = [0, 0, 0]
            for vals, x in enumerate(arr):
                for i in range(1, 4):
                    if vals[i] > a[i]:
                        a[i] = vals[x][i]
            return a
        else:
            max_count = 0
            max_value = 0
            for x, i in enumerate(arr):
                if i > max_count:
                    max_count = i
                    max_value = x
            return max_value 


    def plotGS(self, title=None):
        brightness = [0] * 256
        for x in self.image:
            for y in x:
                brightness[y] += 1
        plot.plot(brightness, color='grey')
        if title:
            plot.title(title)
        plot.show()

    def hist(self, title=None):
        plot.hist(self.image.reshape(-3, 1), 256, [0, 256])
        if title:
            plot.title(title)
        plot.show()

    def spaceToBGR(self):
        match self.space:
            case ColourSpace.BGR:
                pass
            case ColourSpace.RGB:
                self.image = cv2.cvtColor(self.image, cv2.COLOR_RGB2BGR)
            case ColourSpace.HSV:
                self.image = cv2.cvtColor(self.image, cv2.COLOR_HSV2BGR)
            case ColourSpace.YUV:
                self.image = cv2.cvtColor(self.image, cv2.COLOR_YUV2BGR)

    def colourSpace(self, space):
        if space == self.space:
            return

        # convert anything to bgr
        self.spaceToBGR()
        
        # convert bgr to anything
        match space:
            case ColourSpace.RGB:
                self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2RGB)
            case ColourSpace.HSV:
                self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2HSV)
            case ColourSpace.YUV:
                self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2YUV)

        self.space = space

    def grayscale(self, gs=ColourSpace.RGBGS):
        if self.space != ColourSpace.BGR and self.space != ColourSpace.RGB:
            self.spaceToBGR()
        if gs == ColourSpace.RGBGS:
            self.image = np.mean(self.image, axis=2).astype(np.uint8)
        elif gs == ColourSpace.YUVGS:
            self.image = np.dot(self.image[..., :3], [0.299, 0.587, 0.114]).astype(np.uint8)

    def thresholdGS(self, threshold=128):
        if hasattr(threshold, "__len__"):
            self.image = np.where(self.image < threshold[0], 0, self.image)
            self.image = np.where(self.image > threshold[1], 255, self.image)
            mask = (self.image != 0) & (self.image != 255)
            self.image = np.where(mask, 128, self.image)
        else:
            self.image = np.where(self.image < threshold, 0, 255).astype(np.uint8)

    def scale(self, factor):
        self.image = cv2.resize(self.image, None, fx=factor, fy=factor)
    
    @staticmethod
    def awaitKey(delay = 0):
        cv2.waitKey(delay)

class Draw(POC):
    def __init__(self, size = [512, 512], name = None):
        self.size = size
        self.image = np.zeros((*size, 3), dtype=np.uint8)
        self.imageName = 'draw' if not name else name

    def draw(self, colour, start = [0, 0], end = None):
        end = self.size if not end else end
        self.image[start[0]:end[0], start[1]:end[1]] = colour