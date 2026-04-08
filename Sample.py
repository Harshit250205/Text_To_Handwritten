# This code uses the pywhatkit library to convert a given text into handwriting and saves it as an image file named "demo1.png".
#  The handwriting color is set to a shade of blue (RGB: [0, 0, 138]).
#  After the conversion is complete, it prints "END" to indicate that the process has finished.
#  But the previous code is more complex and creates a custom handwritten image using the PIL library, allowing for more control over the font size, line spacing, and random offsets to create a more authentic handwriting effect.
#  APIs like pywhatkit provide a simpler interface for converting text to handwriting, while the custom code using PIL allows for more customization and control over the final output. Depending on your needs, you can choose either approach to achieve the desired result.


import pywhatkit as pw

txt = """In literary theory, a text is any object that can be  
whether this object is a work of literature, a street sign
an arrangement of buildings on a city block, or styles of clothing.
It is a set of signs that is available to be reconstructed by a reader 
sufficient interpretants are available."""

pw.text_to_handwriting(txt,"demo1.png",[0,0,138])
print("END")

