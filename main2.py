from POC.poc import POC, Draw, ColourSpace

def colourSpaces(i):
    i.colourSpace(ColourSpace.RGB)
    i.show()
    POC.awaitKey()
    i.colourSpace(ColourSpace.BGR)
    i.show()
    POC.awaitKey()
    i.colourSpace(ColourSpace.HSV)
    i.show()
    POC.awaitKey()
    i.colourSpace(ColourSpace.YUV)
    i.show()
    POC.awaitKey()
    i.colourSpace(ColourSpace.RGB)
    i.show()
    POC.awaitKey()

def grayscale(i):
    img = i.copy()
    img.grayscale(ColourSpace.RGBGS)
    img.show()
    POC.awaitKey()
    img = i.copy()
    img.grayscale(ColourSpace.YUVGS)
    img.show()
    POC.awaitKey()

def hist(i):
    img = i.copy()
    img.grayscale(ColourSpace.RGBGS)
    img.hist("RGB Grayscale Histogram")
    img.plotGS("RGB Grayscale Plot")
    img = i.copy()
    img.grayscale(ColourSpace.YUVGS)
    img.hist("YUV Grayscale Histogram")
    img.plotGS("YUV Grayscale Plot")

if __name__ == '__main__':
    i = POC('POC/image.png')
    # i = POC('POC/hdimage.png')
    i.scale(.5)
    colourSpaces(i)
    grayscale(i)
    hist(i)
    POC.awaitKey()