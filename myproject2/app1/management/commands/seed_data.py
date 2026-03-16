from django.core.management.base import BaseCommand
from app1.models import Phone as Phone1, Category as Category1
from app2.models import Phone as Phone2, Category as Category2

class Command(BaseCommand):
    help = 'Seeds the database with initial data including categories'

    def handle(self, *args, **options):
        self.stdout.write('Clearing old data...')
        Phone1.objects.all().delete()
        Category1.objects.all().delete()
        Phone2.objects.all().delete()
        Category2.objects.all().delete()

        self.stdout.write('Seeding App 1 data...')
        cat1_apple = Category1.objects.create(name='Apple')
        cat1_samsung = Category1.objects.create(name='Samsung')
        
        Phone1.objects.create(
            category=cat1_apple,
            name='iPhone 15 Pro', 
            price=1199.99, 
            description='The latest iPhone 15 Pro with Titanium design.',
            image_url='https://m.media-amazon.com/images/I/81SigAnN7iL._AC_SL1500_.jpg'
        )
        Phone1.objects.create(
            category=cat1_samsung,
            name='Samsung Galaxy S24 Ultra', 
            price=1299.99, 
            description='Ultimate Android experience with AI features.',
            image_url='https://m.media-amazon.com/images/I/71WjsZ8nEIL._AC_SL1500_.jpg'
        )

        self.stdout.write('Seeding App 2 data...')
        cat2_google = Category2.objects.create(name='Google')
        cat2_gaming = Category2.objects.create(name='Gaming')
        
        Phone2.objects.create(
            category=cat2_google,
            name='Google Pixel 8 Pro', 
            price=999.99, 
            description='Best camera phone from Google with AI magic.',
            image_url='https://m.media-amazon.com/images/I/71S-A3Y6pAL._AC_SL1500_.jpg'
        )
        Phone2.objects.create(
            category=cat2_gaming,
            name='ASUS ROG Phone 8', 
            price=1099.99, 
            description='Most powerful gaming phone with active cooling.',
            image_url='https://m.media-amazon.com/images/I/61K-K8789cL._AC_SL1500_.jpg'
        )

        self.stdout.write('Data seeded successfully with categories and images!')
