import requests
import os
import json
from django.utils.text import slugify
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from products.models import Product, Category


class Command(BaseCommand):


    help = "Import Products from Json file"

    def category_fetch(self):

        url = "https://fakeapi.net/products/categories"
        
        parrams = {
            'page':1,
            "perPage":10,
        }

        try:
            response = requests.get(url, params=parrams)
            
            if response.status_code == 200:

                return response.json()

            else:
                print(f"error {response.status_code}")
        except Exception as e:
            print(e)

        
    def category_save(self, *args, **options):

        #category_slug = options['category']
        
        #items = self.api_fetch()

        categories = self.category_fetch()

        if not categories:
            print('no categories')
            return
        
        
        for category in categories:

            name = category

            cat = Category.objects.create(
                title = name,
                slug = slugify(name)
            )
            cat.save()
            print(f'{cat.title}: category added')
      
            

        
       # self.stdout.write(self.style.SUCCESS('successfully loaded'))

    def products_fetch(self, category):
            
            params = {
                'page':1,
                'limit':30,
                'category':category
            }
            url = 'https://fakeapi.net/products/'

        
            try:

                response = requests.get(url,params=params)

                if response.status_code == 200:

                    print('data fetched')

                    return response.json()
                
                else:
                    print('error')

            except Exception as e:
                print(e)

    def products_save(self, products, category):

        print('fetching products')


        if not products:
            print('no products')
            return
        
        for product in products:
        

            name = product.get('title')
            product_obj = Product.objects.create(
                category = category,
                name = name,
                slug = slugify(name),
                price = product.get('price'),
                stock = 50

            )
            try:
                print('fetching image')
                image_response = requests.get(product.get('image'))

                if image_response.status_code == 200:
                    print('image fetched')
                    
                    image_name = os.path.basename(product.get('image'))
                    file = ContentFile(image_response.content)

                    product_obj.image.save(
                        image_name,
                        file,
                        save=True
                    )
                
                    print('image saved')
                else:
                    print('no image')
            except Exception as e:
                print(e)

    def handle(self, *args, **options):

        category = self.category_fetch()
        save = self.category_save()

        categories = Category.objects.all()
        print(categories)
        
        

        for category in categories:

            data = self.products_fetch(category)
            print('fetching data')
            products = data.get("data",[])
            self.products_save(products, category)

       # if not data:
       #     continue

        

       # if not products:
        #    print('no products')
        #    continue
            
        

        print('check if its done')

           
            

        

