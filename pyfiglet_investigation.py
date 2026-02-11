import pyfiglet
f = pyfiglet.figlet_format("Aidan", font="graffiti")

fonts = pyfiglet.FigletFont.getFonts()
print(fonts)
print (len(fonts))

for fontname in fonts:
    f = pyfiglet.figlet_format("test", font=fontname)
    print (fontname)
    print (f)

