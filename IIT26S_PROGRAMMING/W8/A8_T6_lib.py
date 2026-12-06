from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def drawSquare(PDwg: Drawing, left=None, top=None, sideLength=None, color=None, strokeColor=None) -> None:
    print("Insert square")
    
    if left is None:
        left = int(input("- Left edge position: "))
    if top is None:
        top = int(input("- Top edge position: "))
    if sideLength is None:
        sideLength = int(input("- Side length: "))
    if color is None:
        color = input("- Fill color: ")
    if strokeColor is None:
        strokeColor = input("- Stroke color: ")

    PDwg.add(Rect(insert=(left, top), size=(sideLength, sideLength), fill=color, stroke=strokeColor))
    
    return None


def drawCircle(PDwg: Drawing, centerX=None, centerY=None, radius=None, color=None, stroke=None) -> None:
    print("Insert circle")
    
    if centerX is None:
        centerX = int(input("- Center X coord: "))
    if centerY is None:
        centerY = int(input("- Center Y coord: "))
    if radius is None:
        radius = int(input("- Radius: "))
    if color is None:
        color = input("- Fill color: ")
    if stroke is None:
        stroke = input("- Stroke color: ")
    
    PDwg.add(Circle(center=(centerX, centerY), r=radius, fill=color, stroke=stroke))
    
    return None


def saveSvg(PDwg: Drawing, filename=None) -> None:
    if filename is None:
        
        filename = input("Insert filename: ")
        print(f'Saving file to "{filename}"')
        Answer = input("Proceed (y/n)?: ")
        if Answer != "y":
            print("Saving cancelled.")
            return None
            
    PDwg.filename = filename          
    PDwg.save(pretty=True, indent=2)  

    print("Vector saved successfully!")
    return None