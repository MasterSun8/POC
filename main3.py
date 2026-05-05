from POC.poc import POC, ColourSpace
from POC.ui import App
import tkinter as tk

def prog(i : POC):
    histdef(i.copy())
    userdef(i.copy())

def hist(i):
    img = i.copy()
    img.grayscale(ColourSpace.RGBGS)
    img.hist("RGB Grayscale Histogram")
    img.plotGS("RGB Grayscale Plot")
    img = i.copy()
    img.grayscale(ColourSpace.YUVGS)
    img.hist("YUV Grayscale Histogram")
    img.plotGS("YUV Grayscale Plot")

def userdef(img : POC, threshold, thrsh=None):
    i = img.copy()
    i.grayscale(ColourSpace.RGBGS)
    try:
        threshold = int(threshold)
        if thrsh is not None:
            thrsh = int(thrsh)
    except ValueError:
        print("Invalid input for threshold(s). Defaulting to 128.")
        threshold = 128
        if thrsh is not None:
            threshold = 85
            thrsh = 180
    if thrsh:
        i.thresholdGS([threshold, thrsh])
        i.show(name="Grayscale")
        POC.awaitKey()
    else:
        i.thresholdGS(threshold=threshold)
        i.show(name="B&W")
        POC.awaitKey()

def histdef(img : POC):
    i = img.copy()
    i.grayscale(ColourSpace.RGBGS)
    i.thresholdGS(threshold=i.common())
    i.show()
    POC.awaitKey()

def getFiles():
    import os
    files = []
    for file in os.listdir("zdj"):
        if file.endswith(".jpg") or file.endswith(".png"):
            files.append(file)
    return files

def setImage(i : POC, name):
    i.setImage(f"zdj/{name}")

if __name__ == "__main__":
    img = POC("zdj/1.jpg")
    i = img.copy()

    root = tk.Tk()
    app = App(root)

    thrsh = app.addEntry("Lower Threshold:", "Progowanie", 0, 0, lambda contents: userdef(i, threshold = contents.get()))
    app.addEntry("Upper Threshold:", "Multiprogowanie", 0, 1, lambda contents: userdef(i, threshold = thrsh.get(), thrsh = contents.get()))

    app.addButton("Histogram:", "Histogram", 0, 2, lambda: hist(i))
    app.addButton(None, "Show", 2, 2, lambda: histdef(i))

    app.addDropdown("Image:", getFiles(), 4, 4, lambda contents: setImage(i, contents.get()))

    app.addEntry("Scale:", "Scale", 0, 4, lambda contents: i.scale(float(contents.get())))

    app.addButton(None, "Show", 6, 4, lambda: i.show())
    
    app.mainloop()