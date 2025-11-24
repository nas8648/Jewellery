from typing import Any
from Jewellery.models import Product
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help="This command insert post date"

    def handle(self,*args:Any,**options:Any):
        # Product.objects.all().delete()

        titles=[
           'Elegant Necklaces',
           'Classic Rings',
           'Bridal Collections',
           'Diamond Earrings',
           'Luxury Bracelets',
           'Gold Bangles',
           'Pendant Sets',
           'Luxury Watches',
           'Brooch Collection',
           'Elegant Anklets',
           'Gemstone Collection',
           'Custom Designs',
        ]

        contents=[
            'Discover finely crafted necklaces that capture grace and sophistication. Each design from Veloura Jewels enhances your charm and adds a touch of timeless beauty to every outfit.',
            'From delicate bands to statement pieces, Veloura’s ring collection celebrates love, elegance, and craftsmanship that lasts a lifetime — perfect for every special moment.',
            'Adorn your big day with our luxurious bridal jewellery. Veloura Jewels brings unmatched brilliance and artistry to make every bride shine with elegance and pride.',
            'Illuminate every occasion with our sparkling diamond earrings — crafted to perfection and designed to bring out your inner glow with Veloura’s signature brilliance.',
            'Our handcrafted bracelets blend luxury with modern charm. Designed for the confident woman, they complement every outfit with effortless sophistication.',
            'Veloura’s gold bangles redefine tradition with contemporary designs. Each bangle reflects purity, grace, and craftsmanship passed down through generations.',
            'Veloura’s pendant sets bring together elegance and simplicity — a perfect balance for daily wear or special evenings where style speaks softly but shines brightly.',
            'Experience timeless sophistication with Veloura’s collection of watches — where precision meets artistry in every elegant tick.',
            'Our exquisite brooches are crafted to elevate your attire with subtle grace, combining creativity and classic artistry in every piece.',
            'Embrace tradition with modern style. Veloura’s anklets shimmer with every step, designed to complement your poise and personality.',
            'Explore the magic of colors with Veloura’s gemstone jewellery — each piece radiates energy, confidence, and elegance in its purest form.',
            'Create your dream jewellery with Veloura’s bespoke service. From sketch to sparkle, we bring your imagination to life with precision and artistry.',
        ]
        
      img_urls = [
    "https://picsum.photos/id/1011/200/300",  # Elegant Necklaces
    "https://picsum.photos/id/1012/200/300",  # Classic Rings
    "https://picsum.photos/id/1013/200/300",  # Bridal Collections
    "https://picsum.photos/id/1014/200/300",  # Diamond Earrings
    "https://picsum.photos/id/1015/200/300",  # Luxury Bracelets
    "https://picsum.photos/id/1016/200/300",  # Gold Bangles
    "https://picsum.photos/id/1018/200/300",  # Pendant Sets
    "https://picsum.photos/id/1020/200/300",  # Luxury Watches
    "https://picsum.photos/id/1023/200/300",  # Brooch Collection
    "https://picsum.photos/id/1025/200/300",  # Elegant Anklets
    "https://picsum.photos/id/1027/200/300",  # Gemstone Collection
    "https://picsum.photos/id/1028/200/300",  # Custom Designs
]


        
       
        for title, content, img_url in zip(titles, contents, img_urls):
            Product.objects.create(title=title, content=content, img_url=img_url)

        self.stdout.write(self.style.SUCCESS("Completed inserting product data!"))