from POC.poc import POC, Draw

def img(img):

    img.show([0], 'Red Channel')
    img.show([1], 'Green Channel')
    img.show([2], 'Blue Channel')

    POC.awaitKey()

def drawer():
    rys = Draw()
    rys.draw([128,  128,  128], [0, 0], [256, 256])
    rys.draw([255,  0,    255], [0, 256], [256, 512])
    rys.draw([0,    255,  255], [256, 0], [512, 256])
    rys.draw([255,    0,  0  ], [256, 256], [512, 512])

    rys.show()
    POC.awaitKey()

if __name__ == '__main__':
    i = POC('POC/image.png')
    i.scale(0.25)
    img(i)
    drawer()