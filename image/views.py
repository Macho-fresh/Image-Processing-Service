from django.shortcuts import render
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializer import ImageSerializer
from .models import Image
from PIL import Image, ImageFont, ImageDraw, ImageFilter

class ImageView(generics.ListCreateAPIView):
    serializer_class = ImageSerializer
    queryset = Image

class RezizeImageView(APIView):
    def get(self, request, id, width, height):
        width = request.query_params.get('width')
        height = request.query_params.get('height')
        image = Image.objects.filter(id=id)
        with Image.open(image) as im:
            im_resized = im.resize((width, height))

        image = im_resized 
        image.save()    

        return Response({
            'image': im_resized,
            'width': width,
            'height': height
        })
    
class RotateImageView(APIView):
    def get(self, request, id, angle):
        angle = request.query_params.get('angle')
        image = Image.objects.filter(id=id)

        with Image.open(image) as im:
            im_rotated = im.rotate(angle=angle)

        image = im_rotated 
        image.save()

        return Response({
            'image': im_rotated,
            'angle': angle
        })

class CropImageView(APIView):
    def get(self, request, id, left, up, right, down):
        left = request.query_params.get('left')
        up = request.query_params.get('up')
        right = request.query_params.get('right')
        down = request.query_params.get('down')

        image = Image.objects.filter(id=id)
        with Image.open(image) as im:
            (left, upper, right, lower) = (left, up, right, down)
            im_crop = im.crop((left, upper, right, lower))

        image = im_crop 
        image.save() 

        return Response({
           
            'cropped-image': im_crop
            
        })    

class WatermarkImageView(APIView):
    def get(self, request, id, text):
        text = request.query_params.get('text')
        image = Image.objects.filter(id=id)

        draw = ImageDraw.Draw(image)

        # use a bitmap font
        font = ImageFont.load("arial.pil")

        draw.text((10, 10), "hello", font=font) 

        image = draw 
        image.save()  

        return Response({
           
            'watermark-image': draw
            
        })   

class FlipImageView(APIView):
    def get(self, request, id, flip):
        flip = request.query_params.get(flip)
        # flip can be of two types FLIP_LEFT_RIGHT or FLIP_TOP_BOTTOM 
        image = Image.objects.filter(id=id)

        if flip == 'FLIP_LEFT_RIGHT':
            with Image.open(image)as im:
                im_flipped = im.transpose(method=Image.Transpose.FLIP_LEFT_RIGHT)

        with Image.open(image)as im:
                im_flipped = im.transpose(method=Image.Transpose.FLIP_TOP_BOTTOM)

        image = im_flipped 
        image.save() 
        return Response({
          
            'flipped-image': im_flipped            
        }) 
    
class BlurImageView(APIView):
    def get(self, request, id):
        image = Image.objects.filter(id=id)

        with Image.open(image)as im:
                im_blur = im.filter(ImageFilter.BLUR)

        image = im_blur
        image.save() 
        return Response({

            'blurred-image': im_blur            
        })         

class GrayscaleImageView(APIView):
    def get(self, request, id):
        image = Image.objects.filter(id=id)
        img = Image.open(image)
        grayscale_img = img.convert('L')

        image = grayscale_img
        image.save() 
        return Response({

            'grayscale_img': grayscale_img            
        }) 

class ConvertImageView(APIView):
    def get(self, request, id, format):  
        image = Image.objects.filter(id=id)
        format = request.query_params.get('format')  
        # format must be in all caps (e.g., 'JPEG', 'PNG', 'GIF', 'BMP')
        img = Image.open(image)

        # JPEG doesn't support transparency. Convert to 'RGB' first if needed.
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')

        img.save('image', 'format') 

        image = img 
        image.save() 
        return Response({
            'converted-image': img           
        }) 
