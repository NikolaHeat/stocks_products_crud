from django.test import TestCase
from logistic.models import Product


class ProductTest(TestCase):
    def test_create_product(self):
        product = Product.objects.create(
            title="Test product",
            description="Test description"
        )
        self.assertEqual(product.title, "Test product")
        self.assertIsNotNone(product.pk)
