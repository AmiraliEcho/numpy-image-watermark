from PIL import Image
import numpy as np

imTxt=Image.open('images/text2.png').convert('L')
im2=Image.open('images/im_3_gray.jpg').convert('L')

width , height=imTxt.size
width2 , height2=im2.size


imArrTxt=np.array(list(imTxt.getdata()),dtype='uint8').reshape(height,width)
imArr2=np.array(list(im2.getdata()),dtype='uint8').reshape(height2,width2)


waterArr=imArrTxt * 0.3 +imArr2 * 0.7
waterArr = waterArr.astype('uint8')

waterIm=Image.fromarray(waterArr)
waterIm.save('outputs/watermarked_image.png')
waterIm.show()