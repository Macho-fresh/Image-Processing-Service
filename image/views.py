from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializer import ImageSerializer
from .models import Images
from PIL import Image, ImageFont, ImageDraw, ImageFilter

class ImageUploadView(generics.ListCreateAPIView):
    serializer_class = ImageSerializer
    queryset = Images.objects.all()
    # permission_classes = [permissions.IsAuthenticated]

class ImageView(APIView):
    def get(self, request, id):
        image = Images.objects.get(id=id)
        return Response({
            'image': image
        })

class RezizeImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]
    def get(self, request, id):
        width = int(request.query_params.get('width'))
        height = int(request.query_params.get('height'))
        image = Images.objects.get(id=id)
        with Image.open(image.image.path) as im:
            im_resized = im.resize((width, height))
        im_resized.save(image.image.path)

        image = im_resized 
        # image.save(im_resized)    

        return Response({
            'message': 'image resized succesfully',
            'width': width,
            'height': height
        })
    
class RotateImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]
    def get(self, request, id):
        angle = int(request.query_params.get('angle'))
        image = Images.objects.get(id=id)

        with Image.open(image.image.path) as im:
            im_rotated = im.rotate(angle=angle)
        im_rotated.save(image.image.path)

        image = im_rotated 
        # image.save()

        return Response({
            'message': 'Image has been rotated',
            'angle': f'{angle} degrees'
        })

class CropImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]
    def get(self, request, id):
        left = int(request.query_params.get('left'))
        up = int(request.query_params.get('up'))
        right = int(request.query_params.get('right'))
        down = int(request.query_params.get('down'))

        if right <= left:
            return Response(
                {'error': 'right must be greater than left'},
                status=400
            )

        if down <= up:
            return Response(
                {'error': 'down must be greater than up'},
                status=400
            )

        image = Images.objects.get(id=id)
        with Image.open(image.image.path) as im:
            (left, upper, right, lower) = (left, up, right, down)
            im_crop = im.crop((left, up, right, down))
        im_crop.save(image.image.path)

        image = im_crop 
        # image.save() 

        return Response({
           
            'message': 'Image has been cropped'
            
        })    

class WatermarkImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]
    def get(self, request, id):
        text = request.query_params.get('text','WaterMark')
        image = Images.objects.get(id=id)

        image_obj = Image.open(image.image.path)

        draw = ImageDraw.Draw(image_obj)

        
        font = ImageFont.load_default()

        draw.text((70, 70), text, font=font) 
        image_obj.save(image.image.path)
        image = image_obj 
        # image.save()  

        return Response({
           
            'message': 'watermark has been added'
            
        })   

class FlipImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]

    def get(self, request, id):
        flip = request.query_params.get('flip')
        # flip can be of two types FLIP_LEFT_RIGHT or FLIP_TOP_BOTTOM 
        image = Images.objects.get(id=id)

        if flip == 'FLIP_LEFT_RIGHT':
            with Image.open(image.image.path)as im:
                im_flipped = im.transpose(method=Image.Transpose.FLIP_LEFT_RIGHT)
            im_flipped.save(image.image.path)
        with Image.open(image.image.path)as im:
                im_flipped = im.transpose(method=Image.Transpose.FLIP_TOP_BOTTOM)
        im_flipped.save(image.image.path)

        image = im_flipped 
        # image.save() 
        return Response({
          
            'message': 'image has been fipped'           
        }) 
    
class BlurImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]

    def get(self, request, id):
        image = Images.objects.get(id=id)

        with Image.open(image.image.path)as im:
                im_blur = im.filter(ImageFilter.BLUR)
        im_blur.save(image.image.path)

        image = im_blur
        # image.save('image.jpg') 
        return Response({

            'message': 'Image has been blurred'            
        })         

class GrayscaleImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]

    def get(self, request, id):
        image = Images.objects.get(id=id)
        img = Image.open(image.image.path)
        grayscale_img = img.convert('L')
        grayscale_img.save(image.image.path)
        image = grayscale_img
        # image.save() 
        return Response({

            'message': 'Image has grayscale'            
        }) 

class ConvertImageView(APIView):
    # permission_classes = [permissions.IsAuthenticated]

    def get(self, request, id):  
        image = Images.objects.get(id=id)
        # print('hello')
        format = request.query_params.get('format')  
        # format must be in all caps (e.g., 'JPEG', 'PNG', 'GIF', 'BMP')
        img = Image.open(image.image.path)

        # JPEG doesn't support transparency. Convert to 'RGB' first if needed.
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')

        img.save(image.image.path, 'format') 

        image = img 
        # image.save() 
        return Response({
            'message': 'Image has been converted'           
        }) 
